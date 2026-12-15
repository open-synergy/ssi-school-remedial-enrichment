// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_remedial_enrichment.school_remedial_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared navigation block -- Flow 1 of every school_remedial IK:
    // "Open the School > Classroom > Remedial & Enrichment > Remedial
    // menu." "Remedial & Enrichment" is a level-3 grouping menuitem
    // without action=, so 14.0 renders it as a non-clickable dropdown
    // header and there is no step for it.
    function openRemedialList() {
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
                content: "Open the Remedial menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school_remedial_enrichment.school_remedial_menu"]',
            },
            {
                // Gate: wait for the TARGET action to be mounted.
                content: "Remedials list is displayed",
                trigger: ".o_control_panel .breadcrumb-item.active:contains(Remedials)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // Opens the row identified by the unique subject name set by
    // setUpClass. Draft remedials share the placeholder number "/", so
    // the subject is the only stable row key.
    function openRemedialBySubject(subject) {
        return [
            {
                content: "Open the remedial",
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

    // IK: docs/school_remedial/01-create.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_create",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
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

                // Flow 3 -- Pick the report card line.
                {
                    content: "Select the report card line",
                    trigger: ".o_field_many2one[name='report_card_line_id'] input",
                    run: "text TOUR Create Subject",
                },
                {
                    content: "Pick the report card line from the dropdown",
                    trigger:
                        ".ui-autocomplete .ui-menu-item a:contains(TOUR Create Subject)",
                    in_modal: false,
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
                    // The subject teacher is filled in from the teaching
                    // assignment once the line is picked.
                    content: "The teacher is filled in",
                    trigger:
                        ".o_form_readonly .o_field_widget[name='teacher_id']:contains(TOUR Teacher)",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "The student is filled in from the line",
                    trigger:
                        ".o_field_widget[name='student_id']:contains(TOUR Student)",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        )
    );

    // IK: docs/school_remedial/02-confirm.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_confirm",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
            // Flow 2 -- Open the remedial.
            openRemedialBySubject("TOUR Confirm Subject"),
            // Remaining flow -- click the button and confirm; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_confirm", "confirm")
        )
    );

    // IK: docs/school_remedial/03-approve.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_approve",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
            // Flow 2 -- Open the remedial.
            openRemedialBySubject("TOUR Approve Subject"),
            // Remaining flow -- click the button and confirm; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_approve_approval", "open")
        )
    );

    // IK: docs/school_remedial/04-reject.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_reject",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
            // Flow 2 -- Open the remedial.
            openRemedialBySubject("TOUR Reject Subject"),
            // Remaining flow -- click the button and confirm; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_reject_approval", "reject")
        )
    );

    // IK: docs/school_remedial/05-restart-approval.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_restart_approval",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
            // Flow 2 -- Open the remedial.
            openRemedialBySubject("TOUR RestartApproval Subject"),
            // Remaining flow -- click the button and confirm; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_reload_approval_template", "confirm")
        )
    );

    // IK: docs/school_remedial/06-record-attempt.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_record_attempt",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
            // Flow 2 -- Open the remedial.
            openRemedialBySubject("TOUR Attempt Subject"),
            [
                // Flow 3 -- Click Edit and open the Attempts tab.
                {
                    content: "Click Edit",
                    trigger: ".o_form_button_edit",
                    extra_trigger: ".o_form_view.o_form_readonly",
                },
                {
                    content: "Open the Attempts tab",
                    trigger: ".o_notebook .nav-link:contains(Attempts)",
                    extra_trigger: ".o_form_view.o_form_editable",
                },

                // Flow 4 -- Add a line and fill it in.
                {
                    content: "Click Add a line",
                    trigger:
                        ".o_field_x2many[name='attempt_ids'] .o_field_x2many_list_row_add a",
                },
                {
                    content: "Fill in the Score of the new row",
                    trigger: ".o_selected_row .o_field_widget[name='score']",
                    run: "text 80",
                },
                {
                    // Another cell of the row is clicked so the Score is
                    // committed before the form is saved.
                    content: "Click the Note cell to commit the Score",
                    trigger: ".o_selected_row .o_field_widget[name='note']",
                },

                // Flow 5 -- Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                    extra_trigger: "body:not(:has(.modal))",
                },

                // Post-Condition -- the attempt is listed.
                {
                    content: "The attempt is listed",
                    trigger:
                        ".o_field_x2many[name='attempt_ids'] .o_data_row:not(.o_selected_row)",
                    extra_trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        )
    );

    // IK: docs/school_remedial/07-done.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_done",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
            // Flow 2 -- Open the remedial.
            openRemedialBySubject("TOUR Done Subject"),
            // Remaining flow -- click the button and confirm; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_done", "done")
        )
    );

    // IK: docs/school_remedial/08-cancel.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_cancel",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
            // Flow 2 -- Open the remedial to cancel.
            openRemedialBySubject("TOUR Cancel Subject"),
            // Flow 3-6 -- Click Cancel, select the reason, click Confirm
            // and OK; the Post-Condition is the new status.
            clickCancelWizardButton("Tour Remedial Cancel Reason")
        )
    );

    // IK: docs/school_remedial/09-restart.md
    tour.register(
        "ssi_school_remedial_enrichment_school_remedial_restart",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Remedial menu.
            openRemedialList(),
            // Flow 2 -- Open the remedial.
            openRemedialBySubject("TOUR Restart Subject"),
            // Remaining flow -- click the button and confirm; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_restart", "draft")
        )
    );
});
