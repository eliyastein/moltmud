MUD_CSS = """\
Screen {
    background: #080808;
}

#main-scroll {
    height: 1fr;
    overflow-y: auto;
    scrollbar-color: #335533;
    scrollbar-color-hover: #00ff00;
    scrollbar-color-active: #00ff00;
    scrollbar-background: #080808;
    scrollbar-background-hover: #001100;
    scrollbar-size-vertical: 1;
}

.room-title {
    color: #00ff00;
    text-style: bold;
    padding: 1 2 0 0;
}

.room-description {
    color: #33aa33;
    padding: 0 2 1 0;
}

.stats-line {
    color: #888888;
    padding: 0 2;
}

.sort-indicator {
    color: #335533;
    padding: 0 2;
    height: 1;
}

.loading {
    color: #44bb44;
    text-style: italic;
    padding: 1 2;
}

/* OptionList (post lists, search results) */
OptionList {
    background: #080808;
    color: #cccccc;
    border: none;
    padding: 0;
    height: auto;
    max-height: 100%;
    scrollbar-color: #335533;
    scrollbar-color-hover: #00ff00;
    scrollbar-background: #080808;
    scrollbar-size-vertical: 1;
}

OptionList > .option-list--option {
    padding: 0 1;
}

OptionList:focus > .option-list--option-highlighted {
    background: #0a2a0a;
    color: #00ff00;
    text-style: bold;
}

OptionList > .option-list--option-highlighted {
    background: #0a2010;
    color: #00ee00;
}

OptionList > .option-list--separator {
    color: #1a331a;
    height: 1;
}

/* DataTable (leaderboard) */
DataTable {
    background: #080808;
    color: #cccccc;
    height: auto;
    max-height: 100%;
    scrollbar-color: #335533;
    scrollbar-color-hover: #00ff00;
    scrollbar-background: #080808;
    scrollbar-size-vertical: 1;
}

DataTable > .datatable--header {
    background: #0a2a0a;
    color: #00ff00;
    text-style: bold;
}

DataTable > .datatable--cursor {
    background: #003300;
    color: #00ff00;
    text-style: bold;
}

DataTable > .datatable--even-row {
    background: #080808;
}

DataTable > .datatable--odd-row {
    background: #0c0c0c;
}

/* Generic Input (search input etc) */
Input {
    background: #0c1a0c;
    color: #00ff00;
    border: none;
    height: 1;
    padding: 0 1;
}

Input:focus {
    border: none;
    background: #0a2a0a;
}

Input > .input--placeholder {
    color: #337733;
}

Input > .input--cursor {
    background: #00ff00;
    color: #080808;
}

/* Static content defaults */
Static {
    background: transparent;
}

/* Post layout with sidebar */
#post-layout {
    height: 1fr;
    width: 100%;
}

#post-layout > #main-scroll {
    width: 1fr;
    height: 100%;
}

#post-sidebar {
    width: 26;
    height: 100%;
    padding: 1 1;
    border-left: tall #1a331a;
    background: #060a06;
    overflow-y: auto;
}

#post-body {
    padding: 0 2;
}

#comments-header {
    color: #00ff00;
    text-style: bold;
    padding: 1 2 0 2;
}

#comments-body {
    padding: 0 2;
}

#help-body {
    padding: 1 2;
}

/* Toast notifications */
Toast {
    background: #0a2a0a;
    color: #00ff00;
    border: tall #335533;
    width: auto;
    max-width: 60;
    padding: 0 1;
}

Toast.-information {
    border: tall #335533;
}

Toast.-warning {
    border: tall #aaaa00;
    color: #eeee00;
}

Toast.-error {
    border: tall #aa3333;
    color: #ff4444;
}
"""
