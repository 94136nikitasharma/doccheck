# DocCheck design

## 1. Problem
Clinical trial documents are often 100+ pages long. Reviewers check them by hand for missing sections, signature pages, dates and details that don't match. It can take a day or more per document, and tired reviewers miss things.

A small miss can be serious. If one page says "age 18 and above" and another says "16 and above", a site could give medicine to someone who should not get it.

## 2. Users
Document reviewers who check clinical trial files for quality.

In the first minute after uploading a PDF, they want to see:
- whether the file was accepted (right format, readable)
- its status: uploaded, processing, done or failed
- a list of problems found, each with a page number

## 3. What it does
1. **QC report:** checks the PDF against a list of rules and shows each problem with its page number.
2. **Questions and answers:** the user asks about the document and gets an answer with the page it came from.

## 4. What it will not do (version 1)
- **No login or SSO:** I want to finish the main features first.
- **No Celery workers:** there are few uploads, so a simple background task is enough. I would add a queue if uploads grow.
- **No scanned PDFs:** they need OCR, which adds cost and complexity.
- **No signature verification:** public PDFs often have signatures hidden.