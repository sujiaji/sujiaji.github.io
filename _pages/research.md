---
layout: page
permalink: /research/
title: Research
description: My work is mainly about manifold fitting and statistical inference with singularity.
nav: true
nav_order: 1
---

### Publications

<div class="publications">
{% bibliography %}
</div>

{% if site.data.talks.size > 0 %}
### Talks

{% assign current_month = site.time | date: "%Y-%m" %}
<ul class="list-unstyled">
  {% for talk in site.data.talks %}
    <li class="mb-3">
      <div class="small text-muted">
        <time datetime="{{ talk.date }}">{{ talk.date | append: '-01' | date: '%B %Y' }}</time>
        {% if talk.date > current_month %} · Upcoming{% endif %}
      </div>
      <strong>
        {% if talk.url %}
          <a href="{{ talk.url | escape }}">{{ talk.title | escape }}</a>
        {% else %}
          {{ talk.title | escape }}
        {% endif %}
      </strong>
      {% for venue in talk.venues %}
        <div>
          {% if venue.venue_url -%}
            <a href="{{ venue.venue_url | escape }}">{{ venue.name | escape }}</a>
          {%- else -%}
            {{ venue.name | escape }}
          {%- endif -%}, {{ venue.city | escape }}
        </div>
      {% endfor %}
    </li>
  {% endfor %}
</ul>
{% endif %}
