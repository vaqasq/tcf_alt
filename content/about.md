---
title: "About"
description: "A tcf alternative for student comments"
---

### why?
- no intrusion of privacy: No ban on adblockers, no tracking, and anonymous comments (no account required)
- no software bloat (no aws, hashicorp slop, etc.) that makes it cost $6.70/day???
- no ads that completely restrict your access if you have a blocker.
- no constant donation requests 
- no future (or current) anduril employees
- no vibe-coders

### (almost) everything not offered here is available on sis, stellic, and or ira
- schedule builder
- finding classes that fulfill grad requirements
- ira.virginia.edu has the class data like grades + distribution

Other features, like club comments, are very easy to add later.

### tech stack

Hugo SSG (Papermod theme) + Remark42 (docker container) for anon comments behind a Caddy webserver hosted on a cheap vps.

### leave requests at the bottom comment section

Adding an entire infrastructure that automatically pings the SIS api is overkill at the moment. I have added a base of classes that cover the majority of students, and the rest can come as reqested, like adding the classes of an entire department, specific classes, or clubs. This is quite easy as I just use a basic python script to scrap a .txt file.

### usage policy

This site is an independent project and is not affiliated with the University of Virginia or theCourseForum. All content is provided as-is with no warranties of any kind. I am not responsible for the accuracy of any information, the content of any comments, or any decisions you make based on what you read here. You are responsible for what you post. Do not post anything illegal, harassing, or that you do not have the right to share. I may remove content or restrict access at any time for any reason. I may add basic account verification in the future to reduce spam. That verification will not use University of Virginia systems or credentials. By using this site you agree to these terms. If you do not agree, do not use the site.



