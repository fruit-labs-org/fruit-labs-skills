---
title: How to check if a page is indexed by Google
author: <author name>
date: 2026-12-18
---

# How to check if a page is indexed by Google

By <author name>, SEO consultant · Last updated 18 December 2026

If a page isn't indexed, it can't appear in Google Search. The fastest reliable check is the URL Inspection tool in Search Console. This short guide shows the three checks we run on client sites, in order.

## 1. Use URL Inspection

Open Search Console, paste the full URL into the bar at the top and read the status. Google's help page explains each status in detail ([Google Search Console Help](https://support.google.com/webmasters/answer/9012289)). If it says the URL is on Google, you're done. If not, the tool tells you why, such as a noindex rule or a redirect.

## 2. Read the Page indexing report

The report groups every known URL by reason. Not every URL should be indexed. Google says so plainly in its documentation ([Page indexing report](https://support.google.com/webmasters/answer/7440203)). Look for reasons that touch pages you care about.

## 3. Check robots rules

A robots.txt block stops crawling, not indexing. To keep a page out of results, Google recommends a noindex rule instead ([robots.txt introduction](https://developers.google.com/search/docs/crawling-indexing/robots/intro)). We often find staging rules left on live sites after a launch.

### What we see most often

Most cases we see come down to three causes: a leftover noindex tag, a canonical that points somewhere else, or thin pages Google chose not to index. Fix the cause, then ask Google to validate the fix in the report. Validation can take about two weeks.

## Summary

Start with URL Inspection, confirm with the Page indexing report, and check robots rules last. Write down what you changed and when, so you can see whether the fix worked.
