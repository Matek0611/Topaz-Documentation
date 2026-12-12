import json
import uuid
from markdown.extensions import Extension
from markdown.blockprocessors import BlockProcessor
from xml.etree import ElementTree as etree
import topaz_extensions.icons as icons

'''
Format (version and timeline are optional popup details):
:::compatibility
{
    "Windows": [
        {"feature": "x", "support": "full", "version": "10", "timeline": [[true, "x", "2025"]] },
        {"feature": "xxx", "support": "partial", "version": "26", "timeline": [[true, "xxx", "2025"]] }
    ],
    "macOS": [...],
    "Linux": [...],...
}
:::
'''

class CompatibilityBlockProcessor(BlockProcessor):
    @staticmethod
    def append_icon(parent, markup):
        namespace = 'http://www.w3.org/2000/svg'
        icon = etree.fromstring(markup.replace(f' xmlns="{namespace}"', '', 1))
        icon.set('xmlns', namespace)
        icon.set('aria-hidden', 'true')
        parent.append(icon)

    def test(self, parent, block):
        return block.strip().startswith(':::compatibility')
    
    def get_raw_json(self, blocks):
        json_lines = []
        found_end = False

        while blocks:
            block = blocks.pop(0)
            lines = block.splitlines()
            start_idx = 0
                
            for idx, line in enumerate(lines[start_idx:]):
                match line.strip():
                    case ':::compatibility':
                        continue
                    case ':::':
                        found_end = True
                        remaining = lines[start_idx + idx + 1:]
                        if remaining:
                            blocks.insert(0, '\n'.join(remaining))
                        break
                json_lines.append(line)
                
            if found_end:
                break

        return '\n'.join(json_lines)
    
    def generate_compat_item(self, global_parent, parent, feature, system, icon, status, color_class, details):
        parent.set('class', color_class)
        compat_item = etree.SubElement(parent, 'div', {'class': 'compat-table-item'})

        status_icon = etree.SubElement(compat_item, 'span', {
            'class': 'compat-status-icon', 'role': 'img', 'aria-label': status
        })
        self.append_icon(status_icon, icon)
        version = details.get('version')
        timeline = details.get('timeline')
        if not version and not timeline:
            return

        dialog_id = f'dg{uuid.uuid4().hex}'
        title_id = f'{dialog_id}-title'
        title = f'{feature} ({system})'
        dialog = etree.SubElement(global_parent, 'dialog', {
            'id': dialog_id, 'class': 'compat-dialog', 'aria-labelledby': title_id
        })
        top_bar = etree.SubElement(dialog, 'div', {'class': 'compat-dialog-topbar'})
        etree.SubElement(top_bar, 'div', {'id': title_id, 'class': 'compat-dialog-title'}).text = title

        close_form = etree.SubElement(top_bar, 'form', {'method': 'dialog'})
        etree.SubElement(close_form, 'button', {
            'class': 'dialog-close', 'type': 'submit', 'aria-label': 'Close details'
        }).text = '\u00d7'

        if version:
            etree.SubElement(dialog, 'p').text = version
        if timeline:
            timeline_dl = etree.SubElement(dialog, 'dl')
            for supported, note, date in timeline:
                tdt = etree.SubElement(timeline_dl, 'dt', {'class': 'compat-table-dt'})
                self.append_icon(etree.SubElement(tdt, 'div'), icons.ICON_DISC if supported else icons.ICON_SEMI_DISC)
                entry = etree.SubElement(tdt, 'span')
                if date:
                    etree.SubElement(entry, 'strong').text = date
                    etree.SubElement(entry, 'br').tail = note
                else:
                    entry.text = note

        more_button = etree.SubElement(compat_item, 'button', {
            'class': 'compat-details-button',
            'type': 'button',
            'aria-label': f'Compatibility details for {title}',
            'aria-haspopup': 'dialog',
            'onclick': f'document.getElementById("{dialog_id}").showModal()'
        })
        self.append_icon(more_button, icons.ICON_DOTS)
    
    def generate_table(self, parent, data):
        global_parent = etree.SubElement(parent, 'div')
        table = etree.SubElement(etree.SubElement(parent, 'div', {'class': 'compat-block'}), 'table', {'class': 'compat-table'})
        thead = etree.SubElement(table, 'thead')
        tbody = etree.SubElement(table, 'tbody')
        trhead = etree.SubElement(thead, 'tr')
        etree.SubElement(trhead, 'th')

        for system in data.keys():
            thsystem = etree.SubElement(trhead, 'th', {'class': 'compat-table-system'})
            etree.SubElement(thsystem, 'span').text = system

        fresult = {
            feature: {
                os_name: {k: v for k, v in f.items() if k != "feature"}
                for os_name, features in data.items()
                for f in features
                if f["feature"] == feature
            }
            for feature in {f["feature"] for features in data.values() for f in features}
        }

        statuses = {
            'full': (icons.ICON_FULL_COMPATIBILITY, 'Full support', 'compat-supported'),
            'partial': (icons.ICON_PARTIAL_COMPATIBILITY, 'Partial support', 'compat-partial-support'),
            'deprecated': (icons.ICON_DEPRECATED, 'Deprecated', 'compat-deprecated'),
            'experimental': (icons.ICON_EXPERIMENTAL, 'Experimental', 'compat-experimental'),
            'no': (icons.ICON_NO_COMPATIBILITY, 'No support', 'compat-no-support'),
        }

        for fname, fvalue in fresult.items():
            trbody = etree.SubElement(tbody, 'tr')
            tdinfo = etree.SubElement(trbody, 'td')
            tdinfo.text = fname

            for system in data.keys():
                tdinfo = etree.SubElement(trbody, 'td')

                details = fvalue.get(system, {})
                icon, status, color_class = statuses.get(details.get('support'), statuses['no'])
                self.generate_compat_item(global_parent, tdinfo, fname, system, icon, status, color_class, details)
    
    def generate_legend(self, element: etree.Element):
        container = etree.SubElement(element, 'div', {'class': 'compat-table-legend'})
        items = [
            (icons.ICON_FULL_COMPATIBILITY, 'Full support.'),
            (icons.ICON_PARTIAL_COMPATIBILITY, 'Partial support.'),
            (icons.ICON_NO_COMPATIBILITY, 'No support.'),
            (icons.ICON_DEPRECATED, 'Deprecated. Do not use in new scripts.'),
            (icons.ICON_EXPERIMENTAL, 'Experimental. Expect behavior to change in the future.'),
            (icons.ICON_DOTS, 'See implementation notes.')
        ]

        for item in items:
            citem = etree.SubElement(container, 'div', {'class': 'compat-table-legend-item'})
            self.append_icon(etree.SubElement(citem, 'div', {'class': 'compat-table-icon'}), item[0])
            etree.SubElement(citem, 'span').text = item[1]

    def run(self, parent, blocks):
        etree.SubElement(parent, 'h2').text = 'Operating System Compatibility'

        try:
            data = json.loads(self.get_raw_json(blocks))
        except json.JSONDecodeError as e:
            info = etree.SubElement(parent, 'em')
            info.text = f'Invalid compatibility JSON data ({e}).'
            return

        self.generate_table(parent, data)
        self.generate_legend(parent)


class ZensicalCompatibilityTableExtension(Extension):
    def extendMarkdown(self, md):
        md.parser.blockprocessors.register(
            CompatibilityBlockProcessor(md.parser),
            'compatibility_table',
            priority=175
        )


def makeExtension(**kwargs):
    return ZensicalCompatibilityTableExtension(**kwargs)
