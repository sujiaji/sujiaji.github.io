# Run from the Jekyll checkout after the production build.
require 'bibtex'
require 'json'
require 'nokogiri'
require 'pathname'
require 'yaml'

site = Pathname(ARGV.fetch(0, '_site'))
def check(condition, message)
  abort "Site check failed: #{message}" unless condition
end

pages = {}
%w[index.html cv/index.html research/index.html teaching/index.html].each do |file|
  path = site + file
  check(path.file? && path.size.positive?, "missing #{path}")
  pages[file] = Nokogiri::HTML(path.read, nil, 'UTF-8')
end
%w[AGENTS.md .git bin/check-site.rb bin/mirror.py].each do |file|
  check(!(site + file).exist?, "unexpected file in site: #{file}")
end

resume = JSON.parse(File.read('assets/json/resume.json'))
check(JSON.parse((site + 'assets/json/resume.json').read) == resume, 'resume.json changed during build')
cv = pages.fetch('cv/index.html')
resume.each do |key, items|
  next if items.empty?
  check(cv.at_css(%([id="#{key}"])), "CV section missing: #{key}")
end

pdf = 'assets/pdf/CV.pdf'
check(cv.at_css(%(a[href$="/#{pdf}"])), 'missing CV download link')
check((site + pdf).binread == File.binread(pdf) && File.binread(pdf, 5) == '%PDF-', 'incorrect CV download')

papers = BibTeX.open('_bibliography/papers.bib')
check(papers.errors.empty? && !papers.entries.empty?, 'invalid bibliography')
research = pages.fetch('research/index.html')
keys = research.css('[id]').map { |el| el['id'] }
home = pages.fetch('index.html').css('[id]').map { |el| el['id'] }
papers.entries.each_key { |key| check(keys.include?(key), "missing paper: #{key}") }
papers.query('@*[selected=true]').each do |paper|
  check(home.include?(paper.key), "missing featured paper: #{paper.key}")
end

talks = YAML.safe_load(File.read('_data/talks.yml'))
dates = research.css('time[datetime]').map { |el| el['datetime'] }
check(dates == talks.map { |talk| talk.fetch('date') }, 'talk dates or order differ')
teaching = YAML.safe_load(File.read('_data/teaching.yml'))
courses = teaching.flat_map { |group| group.fetch('semesters') }.flat_map { |term| term.fetch('courses') }
codes = pages.fetch('teaching/index.html').css('tbody tr').map { |row| row.at_css('td')&.text&.strip }
check(codes == courses.map { |course| course.fetch('code').to_s }, 'course codes or order differ')
puts "Site verified: #{papers.entries.size} papers, #{talks.size} talks, #{courses.size} courses and matching PDF."
