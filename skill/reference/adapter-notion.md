# Storage adapter: Notion

Uses the Notion connector. If the connector is missing, tell the user which connection is needed (Notion, in Claude's connector settings) and offer Obsidian instead.

## Layout

```
Job applications                 parent page
  Daily application playbook     page, with a "Change log" sub-page
  Job sites                      page, with a "Change log" sub-page
  Tailoring rules                page, with a "Change log" sub-page
  Application Q&A bank           page, with a "Change log" sub-page
  Experiences                    page holding a table, with a "Change log" sub-page
  <First name>'s voice           page, with a "Change log" sub-page
  Setup state                    page
  Applications                   database
```

Ask the user where the parent page should go. If they have no preference, create it as a private page and tell them where it is.

## The eight operations

| Operation | How |
| --- | --- |
| Read a page | Fetch the page. |
| Write a page | Update the page. Fetch it first so a recent edit by the user is not lost. Change only the sections you mean to change. Do not replace the whole page when one section changed. |
| Append to a change log | Append one bullet to the page's "Change log" sub-page: `YYYY-MM-DD: <full sentence>`. |
| Create an application | Create a row in the Applications database with the properties set, and the body from the two sections in `templates/application-note.md` (skip the front matter block, which is for Obsidian). |
| Find duplicates | Query the database by Company and Role, and by the Job description address. Compare Application date with the dedupe window. Match company names loosely. |
| Update a field | Update that row property only. |
| Append a section | Append to the row's page body. Never rewrite the questions and answers section. It is append only. |
| Attach documents | Put the archive links in the Documents field, resume first. See the file upload note below. |

## Database schema

Create the Applications database with every field in `phases/02-storage.md`, using these Notion types:

| Field | Notion type |
| --- | --- |
| Company | Title |
| Role, Location, Salary range, Resume version, Contacts, Comments | Text |
| Position, Status, Work setup, Applied via | Select, with exactly the options in the schema |
| Application date, Posted, First response, Next action date | Date |
| Job description | URL |
| Salary given | Number |
| Documents | Files and media if uploads work, otherwise URL or Text holding links |

Create at least two views if the connector allows: a table of all applications sorted by Application date, newest first, and a board grouped by Status. If views cannot be created from here, tell the user how to add them.

## File upload note

In the system this skill was generalized from, Claude sessions could not upload files into a Notion files property, so the Documents field held Google Drive links. Connectors change, so test it once in phase 2:

1. Try to attach a small test PDF to a test row's Documents property.
2. If it works, use uploads and record "Notion file upload: works" in Setup state.
3. If it does not, make Documents a URL or Text field holding archive links (Google Drive, or the path in the local archive folder), and record "Notion file upload: links only".
4. Delete or archive the test row.

## Write and read test (phase 2)

Create a sub-page "Storage test" under the parent with today's date and a random word, fetch it, compare, then move only that test page to the trash.
