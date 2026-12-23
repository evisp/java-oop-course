"""Draws the Key Concepts maps: python concepts/maps/make_maps.py
Edit the node and edge lists below, run it, and commit the SVGs it writes."""
import math
from html import escape

OUT = str(__import__('pathlib').Path(__file__).parent) + '/'
H = 44


def node(nid, x, y, name, sub, w=124, accent=False, mono=False):
    stroke = 'var(--c-accent)' if accent else 'var(--c-border)'
    fill = 'var(--c-raised)' if accent else 'var(--c-surface)'
    fam = 'JetBrains Mono, monospace' if mono else 'Source Serif 4, Georgia, serif'
    size = 13 if mono else 14
    return (f'<g class="kc-node" data-kc="{nid}"><a href="#kc-{nid}">'
            f'<title>{escape(name)}: {escape(sub)}</title>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{H}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
            f'<text x="{x + 12}" y="{y + 19}" font-family="{fam}" font-size="{size}" font-weight="700" fill="var(--c-ink)">{escape(name)}</text>'
            f'<text x="{x + 12}" y="{y + 35}" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">{escape(sub)}</text>'
            f'</a></g>')


def edge(ids, pts, label=None, lx=0, ly=0, anchor='middle'):
    """pts: list of (x, y); the arrowhead goes on the last point."""
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    px, py = -uy * 5, ux * 5
    path = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    s = (f'<g class="kc-edge" data-kc="{ids}">'
         f'<path d="{path}" fill="none" stroke="var(--c-muted)" stroke-width="1.5" opacity="0.7"/>'
         f'<polyline points="{bx + px:.1f},{by + py:.1f} {x2},{y2} {bx - px:.1f},{by - py:.1f}" fill="none" stroke="var(--c-muted)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.7"/>')
    if label:
        s += (f'<text x="{lx}" y="{ly}" text-anchor="{anchor}" font-family="JetBrains Mono, monospace" '
              f'font-size="10" fill="var(--c-accent)">{escape(label)}</text>')
    return s + '</g>'


def svg(w, h, title, desc, parts):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" xmlns="http://www.w3.org/2000/svg">'
            f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>' + ''.join(parts) + '</svg>')


# ---------------------------------------------------------------- module 1
m1 = [
    edge('class object', [(322, 64), (322, 128)], 'describes', 330, 101, 'start'),
    edge('constructor object', [(144, 152), (258, 152)], 'builds', 201, 145),
    edge('class static', [(384, 42), (498, 42)], 'owns', 441, 35),
    edge('reference object', [(500, 152), (386, 152)], 'points at', 443, 145),
    edge('object field', [(300, 174), (225, 238)], 'knows', 256, 210, 'end'),
    edge('object method', [(344, 174), (359, 238)], 'does', 360, 210, 'start'),
    edge('reference null', [(600, 174), (650, 238)], 'may be', 632, 204, 'start'),
    edge('list reference', [(532, 240), (548, 176)], 'holds', 534, 212, 'end'),
    edge('foreach list', [(636, 340), (565, 286)], 'visits', 610, 318, 'start'),
    edge('field encapsulation', [(212, 284), (262, 338)], 'private', 232, 318, 'end'),
    edge('method encapsulation', [(362, 284), (330, 338)], 'checks', 352, 318, 'start'),
    edge('encapsulation invariant', [(365, 362), (428, 362)], 'protects', 397, 355),
    edge('final field', [(100, 340), (176, 286)], 'fixes', 132, 318, 'end'),
    node('class', 260, 20, 'Class', 'the description'),
    node('static', 500, 20, 'static', 'one per class', mono=True),
    node('constructor', 20, 130, 'Constructor', 'runs once, at new'),
    node('object', 260, 130, 'Object', 'state + behaviour', accent=True),
    node('reference', 500, 130, 'Reference', 'an arrow to it'),
    node('field', 150, 240, 'Field', 'what it knows'),
    node('method', 300, 240, 'Method', 'what it does'),
    node('list', 470, 240, 'List', 'many references', mono=True),
    node('null', 616, 240, 'null', 'no object', w=92, mono=True),
    node('final', 20, 340, 'final', 'set once', w=110, mono=True),
    node('encapsulation', 225, 340, 'Encapsulation', 'private + checks', w=140),
    node('invariant', 430, 340, 'Invariant', 'always true'),
    node('foreach', 590, 340, 'for-each', 'visits each item', w=116, mono=True),
]
open(OUT + 'module-1.svg', 'w').write(svg(
    720, 400, 'How the Module 1 concepts connect',
    'A class describes objects and owns its static members. A constructor builds an object. '
    'A reference points at an object or may be null, and a list holds many references, visited by a for-each loop. '
    'An object knows things through its fields and does things through its methods. Private fields and checking methods '
    'make up encapsulation, which protects the invariant. final fixes a field once.', m1))

# ---------------------------------------------------------------- module 2
def svg_wide(*args):
    # Wider than the page on a phone: keep the text readable and let the
    # map scroll sideways instead of shrinking.
    return svg(*args).replace('<svg ', '<svg style="min-width: 860px" ', 1)


W = 180


def col_label(x, text, week, kc):
    return (f'<g class="kc-col" data-kc="{kc}"><text x="{x}" y="22" font-family="Inter, sans-serif" font-size="12" font-weight="600" fill="var(--c-muted)">{escape(text)}</text>'
            f'<text x="{x + W}" y="22" text-anchor="end" font-family="JetBrains Mono, monospace" font-size="10" fill="var(--c-muted)">{escape(week)}</text></g>')


def down(ids, x, y_from, y_to, text):
    return edge(ids, [(x + W / 2, y_from + H), (x + W / 2, y_to - 2)], text,
                x + W / 2 + 8, y_from + H + 22, 'start')


A, B, C, D, E = 20, 220, 420, 620, 820
ya = [44, 124, 204, 294, 374]
m2 = [
    col_label(A, 'Who does the work', 'weeks 5-6', 'responsibility'),
    col_label(B, 'Same or not', 'week 5', 'equality'),
    col_label(C, 'A fixed set of values', 'week 6', 'enum'),
    col_label(D, 'Building on a class', 'week 7', 'inheritance'),
    col_label(E, 'Gaps and contracts', 'week 8', 'abstract-class'),
    # column A
    down('srp responsibility', A, ya[0], ya[1], 'one per class'),
    down('responsibility delegation', A, ya[1], ya[2], 'others ask the owner'),
    down('separation model-ui', A, ya[3], ya[4], 'splits a program'),
    node('srp', A, ya[0], 'Single Responsibility', 'one reason to change', w=W, accent=True),
    node('responsibility', A, ya[1], 'Responsibility', 'a job a class owns', w=W),
    node('delegation', A, ya[2], 'Delegation', 'ask, do not reach in', w=W),
    node('separation', A, ya[3], 'Separation of concerns', 'rules apart from talk', w=W),
    node('model-ui', A, ya[4], 'Model and user interface', 'decides / talks', w=W),
    # column B
    down('value-entity equality', B, 44, 124, 'decides the rule'),
    down('equality hashcode', B, 124, 204, 'must agree with'),
    edge('identity equality', [(B + W, 316), (B + W + 12, 316), (B + W + 12, 146), (B + W + 2, 146)], 'implies', B + W + 8, 274, 'end'),
    node('value-entity', B, 44, 'Value and entity', 'which fields decide', w=W),
    node('equality', B, 124, 'Equality', 'equals(): same thing', w=W, accent=True),
    node('hashcode', B, 204, 'Hash code', 'hashCode(), the bucket', w=W),
    node('identity', B, 294, 'Identity', '==: same object', w=W),
    # column C
    edge('enum type-safety', [(C + W / 2, 124), (C + W / 2, 44 + H + 2)], 'gives', C + W / 2 + 8, 44 + H + 22, 'start'),
    down('enum enum-constant', C, 124, 204, 'lists every'),
    down('enum-constant switch-expression', C, 204, 284, 'all covered by'),
    node('type-safety', C, 44, 'Type safety', 'typos do not compile', w=W),
    node('enum', C, 124, 'Enumeration', 'enum: a fixed list', w=W, accent=True),
    node('enum-constant', C, 204, 'Enum constant', 'an object, made once', w=W),
    node('switch-expression', C, 284, 'Switch expression', 'covers every case', w=W),
    # column D
    down('inheritance overriding', D, 44, 124, 'allows'),
    down('overriding polymorphism', D, 124, 204, 'makes possible'),
    down('polymorphism liskov', D, 204, 284, 'safe only with'),
    edge('composition inheritance', [(D + W, 396), (D + W + 12, 396), (D + W + 12, 66), (D + W + 2, 66)], 'instead of', D + W + 8, 356, 'end'),
    node('inheritance', D, 44, 'Inheritance', 'is-a: extends', w=W, accent=True),
    node('overriding', D, 124, 'Overriding', "the subclass's version", w=W),
    node('polymorphism', D, 204, 'Polymorphism', 'one call, own version', w=W),
    node('liskov', D, 284, 'Liskov substitution', "keep the parent's promise", w=W),
    node('composition', D, 374, 'Composition', 'has-a: hold, not extend', w=W),
    # column E
    down('abstract-class abstract-method', E, 44, 124, 'declares'),
    down('abstract-method template-method', E, 124, 204, 'called by'),
    down('interface comparable', E, 294, 374, 'one from Java'),
    down('comparable comparator', E, 374, 454, 'other orders'),
    node('abstract-class', E, 44, 'Abstract class', 'never created alone', w=W, accent=True),
    node('abstract-method', E, 124, 'Abstract method', 'every subclass answers', w=W),
    node('template-method', E, 204, 'Template method', 'final steps, open gaps', w=W),
    node('interface', E, 294, 'Interface', 'a contract: implements', w=W, accent=True),
    node('comparable', E, 374, 'Comparable', 'its own order', w=W, mono=True),
    node('comparator', E, 454, 'Comparator', 'an order from outside', w=W, mono=True),
]
open(OUT + 'module-2.svg', 'w').write(svg_wide(
    1020, 518, 'How the Module 2 concepts connect',
    'Five groups. Who does the work: the Single Responsibility Principle gives each class one responsibility, and '
    'other objects reach it through delegation; separation of concerns splits a program into a model and a user interface. '
    'Same or not: value and entity decide the rule of equality, equality must agree with the hash code, and identity implies equality. '
    'A fixed set of values: an enumeration gives type safety and lists every enum constant, which a switch expression must cover. '
    'Building on a class: inheritance lets a subclass override methods, overriding makes polymorphism possible, polymorphism is safe '
    'only with the Liskov substitution principle, and composition is the alternative to inheritance. '
    'Gaps and contracts: an abstract class declares abstract methods, which a template method calls; an interface is a contract, '
    'Comparable is one from Java that gives a class its own order, and a Comparator supplies other orders.', m2))
print('maps written')

# ---------------------------------------------------------------- module 3
# Week 9 fills the first three columns, week 10 the next two. Later weeks
# add columns to the right.
A3, B3, C3, D3, E3 = 20, 270, 520, 770, 1020

m3 = [
    col_label(A3, 'Failing clearly', 'week 9', 'exception'),
    col_label(B3, 'Two kinds', 'week 9', 'checked-exception'),
    col_label(C3, 'Files', 'week 9', 'io-files'),
    # module 3, column A
    down('exception throw-throws', A3, 44, 124, 'is sent with'),
    down('throw-throws try-catch', A3, 124, 204, 'ends in'),
    down('try-catch stack-trace', A3, 204, 284, 'if never caught'),
    node('exception', A3, 44, 'Exception', 'an object that says why', w=W, accent=True),
    node('throw-throws', A3, 124, 'throw / throws', 'send it up, declare it', w=W, mono=True),
    node('try-catch', A3, 204, 'try / catch', 'handle it here', w=W, mono=True),
    node('stack-trace', A3, 284, 'Stack trace', 'who called whom', w=W),
    # module 3, column B
    edge('exception checked-exception', [(A3 + W, 66), (B3 - 2, 66)], 'expected', (A3 + W + B3) / 2, 60),
    edge('exception unchecked-exception', [(A3 + W, 82), (B3 - 2, 226)], 'a mistake', A3 + W + 8, 120, 'start'),
    down('checked-exception custom-exception', B3, 44, 124, 'yours, e.g.'),
    node('checked-exception', B3, 44, 'Checked', 'catch it or declare it', w=W),
    node('custom-exception', B3, 124, 'Your own exception', 'extends Exception', w=W),
    node('unchecked-exception', B3, 204, 'Unchecked', 'fix the code', w=W),
    # module 3, column C
    edge('checked-exception try-with-resources', [(B3 + W, 66), (C3 - 2, 66)], 'IOException', (B3 + W + C3) / 2, 60),
    down('try-with-resources io-files', C3, 44, 124, 'opens and closes'),
    down('io-files serialization', C3, 124, 204, 'or whole objects'),
    node('try-with-resources', C3, 44, 'try-with-resources', 'always closes the file', w=W, accent=True),
    node('io-files', C3, 124, 'Text and binary', 'characters or bytes', w=W),
    node('serialization', C3, 204, 'Serialization', 'Serializable objects', w=W),
    col_label(D3, 'Finding by key', 'week 10', 'map'),
    col_label(E3, 'Order and turn', 'week 10', 'iteration-order'),
    # module 3, column D
    down('map hash-map', D3, 44, 124, 'found fast with'),
    down('hash-map set', D3, 124, 204, 'keys only'),
    edge('map map-counting', [(D3 + W, 72), (D3 + W + 12, 72), (D3 + W + 12, 316), (D3 + W + 2, 316)], 'to count', D3 + W + 8, 274, 'end'),
    edge('map index', [(D3 + W, 80), (D3 + W + 24, 80), (D3 + W + 24, 396), (D3 + W + 2, 396)], 'as an index', D3 + W + 8, 360, 'end'),
    node('map', D3, 44, 'Map', 'key -> value, one look', w=W, accent=True),
    node('hash-map', D3, 124, 'HashMap', 'hashCode, then equals', w=W, mono=True),
    node('set', D3, 204, 'Set', 'each one once', w=W),
    node('map-counting', D3, 294, 'Counting', 'getOrDefault + 1', w=W),
    node('index', D3, 374, 'Index', 'a second way in', w=W),
    # module 3, column E
    edge('map iteration-order', [(D3 + W, 58), (E3 - 2, 58)], 'order?', (D3 + W + E3) / 2, 52),
    down('iteration-order sorted-collection', E3, 44, 124, 'or sorted'),
    down('deque queue', E3, 214, 294, 'used as a'),
    edge('deque stack', [(E3 + W, 236), (E3 + W + 12, 236), (E3 + W + 12, 396), (E3 + W + 2, 396)], 'or as a', E3 + W + 8, 360, 'end'),
    node('iteration-order', E3, 44, 'Iteration order', 'none, put, or sorted', w=W, accent=True),
    node('sorted-collection', E3, 124, 'TreeMap', 'keys kept sorted', w=W, mono=True),
    node('deque', E3, 214, 'ArrayDeque', 'add and take at both ends', w=W, mono=True),
    node('queue', E3, 294, 'Queue', 'first in, first out', w=W),
    node('stack', E3, 374, 'Stack', 'last in, first out', w=W),
]
open(OUT + 'module-3.svg', 'w').write(svg_wide(
    1240, 440, 'How the Module 3 concepts connect',
    'Failing clearly: an exception is sent with throw and declared with throws, ends in a try and catch, and prints a stack '
    'trace if it is never caught. Two kinds: a problem the program expects is a checked exception, and your own exceptions '
    'are usually checked; a mistake is an unchecked one. Files: an IOException is checked; try-with-resources opens and '
    'closes every file, which holds text or binary data, or whole objects with serialization. '
    'Finding by key: a map finds a value by its key in one look, fast with a HashMap, which uses hashCode and then equals; '
    'a set keeps only the keys; a map is also used to count, and as an index. Order and turn: a map asks in which order '
    'its keys come back, none, the order of put, or sorted with a TreeMap; an ArrayDeque is used as a queue, first in first '
    'out, or as a stack, last in first out.', m3))
