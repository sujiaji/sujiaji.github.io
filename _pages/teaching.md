---
layout: page
permalink: /teaching/
title: Teaching
nav: true
nav_order: 6
---

{% for group in site.data.teaching %}
<section class="mb-4">
  <h3>{{ group.institution | escape }}</h3>
  <p class="text-muted">{{ group.role | escape }}</p>
  <div class="table-responsive">
    <table class="table table-sm">
      <thead>
        <tr>
          <th scope="col">Semester</th>
          <th scope="col">Code</th>
          <th scope="col">Course</th>
        </tr>
      </thead>
      {% for term in group.semesters %}
        <tbody>
          {% for course in term.courses %}
            <tr>
              {% if forloop.first %}
                <th scope="rowgroup" rowspan="{{ term.courses.size }}" class="text-nowrap font-weight-normal">
                  {{ term.semester | replace: '-', '–' | escape }}
                </th>
              {% endif %}
              <td>{{ course.code | escape }}</td>
              <td>
                {% if course.url %}
                  <a href="{{ course.url | escape }}">{{ course.name | escape }}</a>
                {% else %}
                  {{ course.name | escape }}
                {% endif %}
              </td>
            </tr>
          {% endfor %}
        </tbody>
      {% endfor %}
    </table>
  </div>
</section>
{% endfor %}
