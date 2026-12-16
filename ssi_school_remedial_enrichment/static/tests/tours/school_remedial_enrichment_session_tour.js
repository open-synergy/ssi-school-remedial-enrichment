// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_school_remedial_enrichment.school_remedial_enrichment_session_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // Shared navigation block -- Flow 1 of every
        // school_remedial_enrichment_session IK: "Open the School >
        // Classroom > Remedial & Enrichment > Session menu." "Remedial &
        // Enrichment" is a level-3 grouping menuitem without action=, so
        // 14.0 renders it as a non-clickable dropdown header and there is
        // no step for it.
        function openSessionList() {
            return [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the School app",
                    trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
                },
                {
                    content: "Open the Classroom menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_school.menu_school_classroom"]',
                },
                {
                    content: "Open the Session menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_school_remedial_enrichment.school_remedial_enrichment_session_menu"]',
                },
                {
                    // Gate: wait for the TARGET action to be mounted.
                    content: "Sessions list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Enrichment Sessions)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ];
        }

        // Opens the row identified by the unique subject name set by
        // setUpClass. Draft sessions share the placeholder number "/", so
        // the subject is the only stable row key.
        function openSessionBySubject(subject) {
            return [
                {
                    content: "Open the session",
                    trigger: ".o_data_row:contains(" + subject + ") .o_data_cell:first",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open",
                    trigger: ".o_form_view",
                    extra_trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ];
        }

        function statusIs(status) {
            return {
                content: "Status is " + status,
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='" +
                    status +
                    "'].btn-primary",
                extra_trigger: "body:not(:has(.modal))",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            };
        }

        // Clicks a statusbar button, then OK on the confirmation dialog, then
        // waits for the status to settle.
        function clickWorkflowButton(buttonName, status) {
            return [
                {
                    content: "Click the " + buttonName + " button",
                    trigger: ".o_statusbar_buttons button[name='" + buttonName + "']",
                    extra_trigger: ".o_form_view",
                },
                {
                    content: "Confirm the dialog",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },
                statusIs(status),
            ];
        }

        // Clicks the Cancel button that opens the reason wizard, picks the
        // reason, confirms the wizard and the stacked dialog, then waits for
        // the status to settle.
        function clickCancelWizardButton(reason) {
            return [
                {
                    content: "Click the Cancel button",
                    trigger: ".o_statusbar_buttons button:contains(Cancel)",
                    extra_trigger: ".o_form_view",
                },
                {
                    content: "Wizard is open",
                    trigger: ".o_field_widget[name='cancel_reason_id']",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "Select the reason",
                    trigger:
                        ".o_field_widget[name='cancel_reason_id'] label:contains(" +
                        reason +
                        ")",
                },
                {
                    content: "Confirm the wizard",
                    trigger: ".modal-footer button[name='action_confirm']",
                },
                {
                    content: "Confirm the stacked dialog",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },
                statusIs("cancel"),
            ];
        }

        // IK: docs/school_remedial_enrichment_session/01-create.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_create",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                [
                    // Flow 2 -- Click the New button. (14.0: "Create")
                    {
                        content: "Click New",
                        trigger: ".o_list_button_add",
                        extra_trigger: ".o_list_view",
                    },
                    {
                        content: "Form is open in edit mode",
                        trigger: ".o_form_view.o_form_editable",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },

                    // Flow 3 -- Fill in the required fields. Type keeps its
                    // default, Remedial, and Date keeps today.
                    {
                        content: "Select the academic term",
                        trigger: ".o_field_many2one[name='academic_term_id'] input",
                        run: "text TOUR SES Term",
                    },
                    {
                        content: "Pick the academic term from the dropdown",
                        trigger:
                            ".ui-autocomplete .ui-menu-item a:contains(TOUR SES Term)",
                        in_modal: false,
                    },
                    {
                        content: "Select the subject",
                        trigger: ".o_field_many2one[name='subject_id'] input",
                        run: "text TOUR Create Subject",
                    },
                    {
                        content: "Pick the subject from the dropdown",
                        trigger:
                            ".ui-autocomplete .ui-menu-item a:contains(TOUR Create Subject)",
                        in_modal: false,
                    },
                    {
                        content: "Select the subject teacher",
                        trigger: ".o_field_many2one[name='teacher_id'] input",
                        run: "text TOUR Teacher",
                    },
                    {
                        content: "Pick the subject teacher from the dropdown",
                        trigger:
                            ".ui-autocomplete .ui-menu-item a:contains(TOUR Teacher)",
                        in_modal: false,
                    },
                    {
                        content: "Enter the start time",
                        trigger: ".o_field_widget[name='time_start']",
                        run: "text 8:00",
                    },
                    {
                        content: "Enter the end time",
                        trigger: ".o_field_widget[name='time_end']",
                        run: "text 9:30",
                    },

                    // Flow 5 -- Click Save.
                    {
                        content: "Save the record",
                        trigger: ".o_form_button_save",
                    },

                    // Post-Condition -- the record is created in Draft.
                    {
                        content: "Record is saved",
                        trigger:
                            ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                        extra_trigger: ".o_form_view.o_form_readonly",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                    {
                        content: "The subject is shown",
                        trigger:
                            ".o_form_readonly .o_field_widget[name='subject_id']:contains(TOUR Create Subject)",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                    {
                        content: "The subject teacher is shown",
                        trigger:
                            ".o_form_readonly .o_field_widget[name='teacher_id']:contains(TOUR Teacher)",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                ]
            )
        );

        // IK: docs/school_remedial_enrichment_session/02-fill-participants.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_fill_participants",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                // Flow 2 -- Open the session.
                openSessionBySubject("TOUR Fill Subject"),
                [
                    // Flow 3 -- Click the Fill Participants button.
                    {
                        content: "Click Fill Participants",
                        trigger:
                            ".o_statusbar_buttons button[name='action_fill_participants']",
                        extra_trigger: ".o_form_view",
                    },
                    {
                        // Gate: the Attendees counter is 0 until the
                        // participants are filled, so 1 proves the form was
                        // reloaded with them before the tab is opened.
                        content: "The attendee counter shows the participant",
                        trigger: ".oe_button_box .o_stat_value:contains(1)",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                    {
                        content: "Open the Attendances tab",
                        trigger: ".o_notebook .nav-link:contains(Attendances)",
                        extra_trigger: ".o_form_view",
                    },
                    // Post-Condition -- the session had no attendance line, so
                    // a row can only come from the filled participants.
                    {
                        content: "The participant is listed",
                        trigger:
                            ".o_field_x2many[name='attendance_ids'] .o_data_row:contains(TOUR Student)",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                ]
            )
        );

        // IK: docs/school_remedial_enrichment_session/03-record-attendance.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_record_attendance",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                // Flow 2 -- Open the session.
                openSessionBySubject("TOUR Attendance Subject"),
                [
                    // Flow 3 -- Click Edit and open the Attendances tab.
                    {
                        content: "Click Edit",
                        trigger: ".o_form_button_edit",
                        extra_trigger: ".o_form_view.o_form_readonly",
                    },
                    {
                        content: "Open the Attendances tab",
                        trigger: ".o_notebook .nav-link:contains(Attendances)",
                        extra_trigger: ".o_form_view.o_form_editable",
                    },

                    // Flow 4 -- Add a line and fill it in.
                    {
                        content: "Click Add a line",
                        trigger:
                            ".o_field_x2many[name='attendance_ids'] .o_field_x2many_list_row_add a",
                    },
                    {
                        content: "Fill in the Remedial of the new row",
                        trigger:
                            ".o_selected_row .o_field_widget[name='remedial_id'] input",
                        run: "text REM",
                    },
                    {
                        content: "Pick the remedial from the dropdown",
                        trigger: ".ui-autocomplete .ui-menu-item a:contains(REM/)",
                        in_modal: false,
                    },
                    {
                        // Another cell of the row is clicked so the Remedial is
                        // committed before the form is saved.
                        content: "Click the Note cell to commit the Remedial",
                        trigger: ".o_selected_row .o_field_widget[name='note']",
                    },

                    // Flow 7 -- Click Save.
                    {
                        content: "Save the record",
                        trigger: ".o_form_button_save",
                        extra_trigger: "body:not(:has(.modal))",
                    },

                    // Post-Condition -- the attendance is listed.
                    {
                        content: "The attendance is listed",
                        trigger:
                            ".o_field_x2many[name='attendance_ids'] .o_data_row:not(.o_selected_row)",
                        extra_trigger: ".o_form_view.o_form_readonly",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                ]
            )
        );

        // IK: docs/school_remedial_enrichment_session/04-confirm.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_confirm",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                // Flow 2 -- Open the session.
                openSessionBySubject("TOUR Confirm Subject"),
                // Remaining flow -- click the button and confirm; the
                // Post-Condition is the new status on the statusbar.
                clickWorkflowButton("action_confirm", "confirm")
            )
        );

        // IK: docs/school_remedial_enrichment_session/05-approve.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_approve",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                // Flow 2 -- Open the session.
                openSessionBySubject("TOUR Approve Subject"),
                // Remaining flow -- click the button and confirm; the
                // Post-Condition is the new status on the statusbar.
                clickWorkflowButton("action_approve_approval", "done")
            )
        );

        // IK: docs/school_remedial_enrichment_session/06-reject.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_reject",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                // Flow 2 -- Open the session.
                openSessionBySubject("TOUR Reject Subject"),
                // Remaining flow -- click the button and confirm; the
                // Post-Condition is the new status on the statusbar.
                clickWorkflowButton("action_reject_approval", "reject")
            )
        );

        // IK: docs/school_remedial_enrichment_session/07-restart-approval.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_restart_approval",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                // Flow 2 -- Open the session.
                openSessionBySubject("TOUR RestartApproval Subject"),
                // Remaining flow -- click the button and confirm; the
                // Post-Condition is the new status on the statusbar.
                clickWorkflowButton("action_reload_approval_template", "confirm")
            )
        );

        // IK: docs/school_remedial_enrichment_session/08-cancel.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_cancel",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                // Flow 2 -- Open the session to cancel.
                openSessionBySubject("TOUR Cancel Subject"),
                // Flow 3-6 -- Click Cancel, select the reason, click Confirm
                // and OK; the Post-Condition is the new status.
                clickCancelWizardButton("Tour Session Cancel Reason")
            )
        );

        // IK: docs/school_remedial_enrichment_session/09-restart.md
        tour.register(
            "ssi_school_remedial_enrichment_school_remedial_enrichment_session_restart",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Session menu.
                openSessionList(),
                // Flow 2 -- Open the session.
                openSessionBySubject("TOUR Restart Subject"),
                // Remaining flow -- click the button and confirm; the
                // Post-Condition is the new status on the statusbar.
                clickWorkflowButton("action_restart", "draft")
            )
        );
    }
);
