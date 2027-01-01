<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="880" alt="Roopesh. I find out why software is slow, then prove the fix. Checkout in a demo shop, slowest 5% of requests under load: 1082 ms with one query per cart item, 142 ms with one query.">
</picture>

Third-year computer science student at Amrita Vishwa Vidyapeetham, Chennai. I work mostly on backend systems in Java and Python, and I'm looking for a software engineering internship for summer 2027.

## DevBuddy

[**DevBuddy**](https://github.com/Roopesh29-2006/Devbuddy1) finds out why a web app slows down when many people use it. I build it with [Mukesh](https://github.com/mukeshs464).

- It load-tests the app on your own machine and traces each request to the step that causes the delay.
- It proves a fix by running your tests and the same load on a copy of the code, before and after.
- The pass or fail verdict comes from measurements, not from the AI. The AI plans and explains.

Built with Java 21, Google ADK, OpenTelemetry and PostgreSQL. Selected for the final of the UDGAM startup expo at IIT Guwahati, January 2027.

## Open source

I run DevBuddy on real projects. All three django-oscar fixes came out of that.

| Pull request | Measured result | Status |
| :-- | :-- | :-- |
| [django-oscar #4684](https://github.com/django-oscar/django-oscar/pull/4684)<br>Load related product data together on offer pages | 196 queries down to 31 on the offer list | ![Status of pull request 4684](https://img.shields.io/github/pulls/detail/state/django-oscar/django-oscar/4684?label=&style=flat-square) |
| [django-oscar #4698](https://github.com/django-oscar/django-oscar/pull/4698)<br>Take payment once when an order is submitted twice | Double payments in 60 of 60 tries, now 0 | ![Status of pull request 4698](https://img.shields.io/github/pulls/detail/state/django-oscar/django-oscar/4698?label=&style=flat-square) |
| [django-oscar #4697](https://github.com/django-oscar/django-oscar/pull/4697)<br>Fix a server error when two shoppers add the same new product | 16 server errors in 60 tries, now 0 | ![Status of pull request 4697](https://img.shields.io/github/pulls/detail/state/django-oscar/django-oscar/4697?label=&style=flat-square) |
| [Railpack #861](https://github.com/railwayapp/railpack/pull/861)<br>Show which other languages matched a project | Wrong-language builds are easier to diagnose | ![Status of pull request 861](https://img.shields.io/github/pulls/detail/state/railwayapp/railpack/861?label=&style=flat-square) |

## Other projects

**[City emergency response](https://github.com/Roopesh29-2006/Agentic-ai---k-hacks)** won first prize in the Agentic AI track at K! Hacks 4.0, Anna University. Agents for each city department propose actions, a safety check blocks harmful ones, and an operator approves the plan. Built in 24 hours with [Rohit Surya](https://github.com/rohitsurya3010) and [Inbarasu](https://github.com/Inba2468).

**[Twist Test](https://github.com/LogaMathesh/GHCI)** checks whether a language model still gives the right answer when a question is reworded. I built the analysis and report module and the pipeline that connects the team's four modules.

**[AquaSentinel](https://github.com/Roopesh29-2006/sss-sonar-ai)** outlines shipwrecks in side-scan sonar images and flags unknown objects for a person to check. PyTorch, FastAPI and React.

**[AFib monitor](https://github.com/Roopesh29-2006/AFib-TinyML-Final)** reads heartbeats from a pulse sensor on an ESP32 and shows them on a live dashboard. Research prototype, not a medical device.

## What I work with

Java, Spring Boot, Python, FastAPI, PostgreSQL, React, TypeScript, Docker, PyTorch and OpenCV.
