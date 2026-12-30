.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

==============================
School Remedial and Enrichment
==============================

Manages the remedial of the students of a school. The subject teacher makes
a remedial from one scored line of a report card whose score is below the
minimum score (KKM) of the subject. The remedial is confirmed and must be
approved by the curriculum validator before it runs. While it runs, the
teacher records the attempts of the student (date, method and score), up to
the maximum number of attempts set on the company. The final score of the
remedial is computed from the attempts by the rule set on the company: capped
at the minimum score (default), the highest attempt, or the last attempt. The
initial score is kept and never rewritten, and the result is passed when the
final score reaches the minimum score. The final score and the result are
frozen once the remedial is Done: a later change of the rule on the company
only applies to remedials that are not Done yet. A Done remedial can be
cancelled by the validator; it is restarted from Cancelled, and its final
score is then computed again by the rule that applies at that time. The score
of the report card is never changed by a remedial.

The rule, the maximum number of attempts and the enrichment threshold are set
per company in the Settings screen, in the *Remedial & Enrichment* block of the
School settings.

Subject Teacher
===============

The teacher of a new remedial or enrichment is the main teacher of the subject
of the student. When the student takes the subject in a subject class group,
it is the main teacher of that group. When the student is in no group for the
subject, or the group has no active main teacher, it is the main teacher of the
subject in the homeroom.

Enrichment
==========

Manages the enrichment of the students whose score is far above the minimum
score. The subject teacher makes an enrichment from one scored line of a
report card, and records the challenge given to the student. Like a remedial,
the enrichment is confirmed and must be approved by the curriculum validator
before it runs. When it is finished, the teacher records the note of its
result. An enrichment never changes any score: the initial score is copied
once from the report card line, and the score of the report card is never
written.

Remedial and Enrichment Session
===============================

Manages the meetings in which several students attend a remedial or an
enrichment at once. The subject teacher schedules a session for one subject
in one academic term, with the date, the time, the place and the material.
The participants are filled in from the remedials, or the enrichments for an
enrichment session, that are on progress with the same subject and academic
term, and the teacher records the attendance of each participant as present,
sick, excused or absent. The session needs at least one attendance line and is
finished when the curriculum validator approves it. A session never changes a
remedial, an enrichment or any score.

Create from the Report Card
===========================

A wizard makes the remedials and the enrichments of a whole academic term from
the report cards. The user chooses the academic term and, if wanted, a homeroom,
a subject and the type of document. The wizard proposes a remedial for every
scored line whose final score is under the minimum score, and an enrichment for
every line whose final score reaches the enrichment threshold. The threshold is
set on the company either as a fixed score or as a margin above the minimum
score of the line. Lines without a minimum score, not yet scored or of a
cancelled report card are not proposed, and neither are lines whose student
already has an active document of the same type for the subject and the term.
The user ticks the proposals and the wizard makes the documents in draft, so
running it again never makes a duplicate. The lines of a report card show the
status and the final score of their remedial for information only; the score of
the report card is never written. The Reporting menu holds the pivot and graph
recap of the remedials and the enrichments by homeroom and subject, and the
list of the remedials not completed yet.

Sub Subjects
============

A subject that is split into sub subjects is handled per sub subject. Without
sub subjects nothing changes.

* A remedial and an enrichment can name a **Sub Subject** of their subject.
  Its main teacher is taken from the subject class group of the student, or
  from the homeroom.
* The learning objectives of a remedial with a sub subject are limited to the
  objectives of that sub subject.
* A student may have one active document per sub subject, subject and term.
* The wizard *Create from Report Card* proposes one document per sub subject.

Work Instruction
================

* `Create the Remedials and Enrichments from the Report Card <docs/create_remedial_enrichment/01-create-documents.md>`_
* `Create the Remedials and Enrichments of a Subject with Sub Subjects <docs/create_remedial_enrichment/02-create-sub-subject-documents.md>`_
* `Create a Remedial <docs/school_remedial/01-create.md>`_
* `Confirm a Remedial <docs/school_remedial/02-confirm.md>`_
* `Approve a Remedial <docs/school_remedial/03-approve.md>`_
* `Reject a Remedial <docs/school_remedial/04-reject.md>`_
* `Restart the Approval of a Remedial <docs/school_remedial/05-restart-approval.md>`_
* `Record an Attempt of a Remedial <docs/school_remedial/06-record-attempt.md>`_
* `Finish a Remedial <docs/school_remedial/07-done.md>`_
* `Cancel a Remedial <docs/school_remedial/08-cancel.md>`_
* `Restart a Remedial <docs/school_remedial/09-restart.md>`_
* `Create an Enrichment <docs/school_enrichment/01-create.md>`_
* `Confirm an Enrichment <docs/school_enrichment/02-confirm.md>`_
* `Approve an Enrichment <docs/school_enrichment/03-approve.md>`_
* `Reject an Enrichment <docs/school_enrichment/04-reject.md>`_
* `Restart the Approval of an Enrichment <docs/school_enrichment/05-restart-approval.md>`_
* `Finish an Enrichment <docs/school_enrichment/06-done.md>`_
* `Cancel an Enrichment <docs/school_enrichment/07-cancel.md>`_
* `Restart an Enrichment <docs/school_enrichment/08-restart.md>`_
* `Create a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/01-create.md>`_
* `Fill the Participants of a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/02-fill-participants.md>`_
* `Record the Attendance of a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/03-record-attendance.md>`_
* `Confirm a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/04-confirm.md>`_
* `Approve a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/05-approve.md>`_
* `Reject a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/06-reject.md>`_
* `Restart the Approval of a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/07-restart-approval.md>`_
* `Cancel a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/08-cancel.md>`_
* `Restart a Remedial and Enrichment Session <docs/school_remedial_enrichment_session/09-restart.md>`_


Installation
============

To install this module, you need to:

1.  Clone the branch 14.0 of the repository https://github.com/open-synergy/ssi-school-remedial-enrichment
2.  Add the path to this repository in your configuration (addons-path)
3.  Update the module list (Must be on developer mode)
4.  Go to menu *Apps -> Apps -> Main Apps*
5.  Search For *School Remedial and Enrichment*
6.  Install the module


Bug Tracker
===========

Bugs are tracked on `GitHub Issues
<https://github.com/open-synergy/ssi-school-remedial-enrichment/issues>`_. In case of trouble, please
check there if your issue has already been reported. If you spotted it first,
help us smash it by providing detailed and welcomed feedback.


Credits
=======

Contributors
------------

* Andhitia Rama <andhitia.r@gmail.com>

Maintainer
----------

.. image:: https://simetri-sinergi.id/logo.png
   :alt: PT. Simetri Sinergi Indonesia
   :target: https://simetri-sinergi.id

This module is maintained by the PT. Simetri Sinergi Indonesia.
