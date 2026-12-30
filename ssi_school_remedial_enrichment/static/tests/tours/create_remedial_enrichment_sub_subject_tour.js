// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_school_remedial_enrichment.create_remedial_enrichment_sub_subject_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/create_remedial_enrichment/02-create-sub-subject-documents.md
        tour.register(
            "ssi_school_remedial_enrichment_create_remedial_enrichment_create_sub_subject_documents",
            {test: true, url: "/web"},
            [
                // Flow 1 -- Open the Create from Report Card menu.
                // "Remedial & Enrichment" is a level-3 grouping menuitem
                // without action=, so 14.0 renders it as a non-clickable
                // dropdown header and there is no step for it.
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
                    content: "Open the Create from Report Card menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_school_remedial_enrichment.create_remedial_enrichment_menu"]',
                },
                {
                    // Gate: wait for the dialog itself, not the form behind it.
                    content: "The wizard is displayed",
                    trigger: ".modal-title:contains(Create from Report Card)",
                    in_modal: false,
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },

                // Flow 2 -- Fill in the Academic Term.
                {
                    content: "Select the academic term",
                    trigger: ".o_field_many2one[name='academic_term_id'] input",
                    run: "text TOUR SUB Term",
                },
                {
                    content: "Pick the academic term from the dropdown",
                    trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR SUB Term)",
                    in_modal: false,
                },

                // Flow 3 -- Click Load Proposal.
                {
                    content: "Click Load Proposal",
                    trigger: "button[name='action_load_proposal']",
                },

                // Flow 4 -- One proposal for each sub subject.
                {
                    content: "The Conversation proposal is listed",
                    trigger:
                        ".o_field_widget[name='line_ids'] .o_data_row:contains(TOUR SUB Conversation)",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "The Grammar proposal is listed",
                    trigger:
                        ".o_field_widget[name='line_ids'] .o_data_row:contains(TOUR SUB Grammar)",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },

                // Flow 5 -- Click Create Documents.
                {
                    content: "Click Create Documents",
                    trigger: ".modal-footer button[name='action_create_document']",
                },

                // Post-Condition -- the remedials with their sub subject.
                {
                    content: "The list of the new remedials is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(School Remedial)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "The Conversation remedial is in the list",
                    trigger: ".o_data_row:contains(TOUR SUB Conversation)",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "The Grammar remedial is in the list",
                    trigger: ".o_data_row:contains(TOUR SUB Grammar)",
                    extra_trigger: "body:not(:has(.modal))",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        );
    }
);
