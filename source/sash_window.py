"""Where every piece of the window goes. Imported by build.py. Sizes are in metres."""
import math, random
from mathutils import Matrix, Vector
NAME = 'Sash window'
from live import Live, control, frame, least, number


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
WALL = control('Wall thickness', 'D', .13, .10, .60)
ACROSS = control('Panes across', 'N', 3, 1, 8, tip='In each sash'); UPPER = control('Rows above', 'U', 3, 1, 8, tip='In the upper sash'); LOWER = control('Rows below', 'B', 2, 1, 8, tip='In the lower sash')
PANE = (control('Pane width', 'X', .197, .08, .8), control('Pane height', 'Y', .248, .08, 1.2)); RAISE = control('Raise', 'R', 0., 0., 2., tip='Slides the lower sash up. It stops before the top')
SIDE, BAR, MEET, TOP, BOTTOM = .045, .018, .032, .045, .070   # widths of the sash's own pieces
GAP = .0025         # room for the sashes to slide
WIDE = ACROSS * PANE[0] + (ACROSS - 1) * BAR + 2 * SIDE + 2 * GAP
rows = lambda n: n * PANE[1] + (n - 1) * BAR
LOW_H, UP_H = rows(LOWER) + BOTTOM + MEET, rows(UPPER) + MEET + TOP
HIGH = LOW_H + UP_H - MEET + GAP   # the opening inside the frame. Zero is the sill
MOVING = [('lower sash', frame(X, Y, (0, -.0190, .0010)), [('LOCATION', 'z', 0., HIGH - LOW_H - .06)], 'location', 2, .0010 + least(RAISE, HIGH - LOW_H - .06))]   # where it starts, how far it goes, and the control that moves it
MATERIALS = {'wood-pine-aged/Aged pine': ['Indoor pine', 'Indoor pine end grain', 'Weathered pine', 'Weathered pine end grain', 'Half-weathered pine', 'Half-weathered pine end grain'], 'window-glass/Window glass': ['Window glass'], 'limewash/Limewash': ['Limewash']}
GROUPS = {'wooden-board/Wooden board': ['Wooden board'], 'window-sash/Window sash': ['Window sash']}


def own_groups(): return (weather_side(),)


def weather_side():
    """Weather side: marks the part of a piece that stands outdoors, measured across the wall, so one piece of wood can be grey outside and brown inside."""
    import bpy
    g = bpy.data.node_groups.new('Weather side', 'GeometryNodeTree'); g.is_modifier = True; I = g.interface; N, L = g.nodes.new, g.links.new
    I.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); I.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); I.new_socket('Assembly', in_out='INPUT', socket_type='NodeSocketObject')
    for n, v, tip in (('Start', 0., 'How far across the wall the weather reaches. The street is towards +Y'), ('Fade', .006, 'How gradually it begins')): s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocketFloat'); s.default_value = v; s.subtype = 'DISTANCE'; s.description = tip
    i = N('NodeGroupInput').outputs; o = N('GeometryNodeObjectInfo'); o.transform_space = 'RELATIVE'; L(i['Assembly'], o.inputs['Object']); inv = N('FunctionNodeInvertMatrix'); L(o.outputs['Transform'], inv.inputs[0]); tp = N('FunctionNodeTransformPoint'); L(N('GeometryNodeInputPosition').outputs[0], tp.inputs[0]); L(inv.outputs[0], tp.inputs[1]); sp = N('ShaderNodeSeparateXYZ'); L(tp.outputs[0], sp.inputs[0])
    end = N('ShaderNodeMath'); L(i['Start'], end.inputs[0]); L(i['Fade'], end.inputs[1]); r = N('ShaderNodeMapRange'); L(sp.outputs[1], r.inputs[0]); L(i['Start'], r.inputs[1]); L(end.outputs[0], r.inputs[2]); st = N('GeometryNodeStoreNamedAttribute'); st.data_type = 'FLOAT'; st.domain = 'POINT'; st.inputs['Name'].default_value = 'weather'; L(i['Geometry'], st.inputs['Geometry']); L(r.outputs[0], next(s for s in st.inputs if s.name == 'Value' and s.enabled)); L(st.outputs[0], N('NodeGroupOutput').inputs[0]); return g


def outdoors(piece, start): piece['then'] = [('Weather side', dict(Assembly='ASSEMBLY', Start=start))]; return piece


def board(name, length, width, thick, x, y, at, seed, wood='Indoor pine', on=None, detail=None, **k):   # length runs along x, and width along y
    return dict(name=name, group='Wooden board', set=dict(dict(Length=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.0022, Edge_wear=.55, Tool_marks=.6, Warp=.08), **k), mat={'Wood': wood, 'End grain': wood + ' end grain'}, at=frame(x, y, at), on=on, detail=detail)


def pieces():
    w, h, d = WIDE / 2, HIGH, WALL / 2; T = .030; out = []
    look = {'Wood': 'Half-weathered pine', 'End grain': 'Half-weathered pine end grain', 'Putty': 'Limewash', 'Glass': 'Window glass'}; sash = dict(Panes_across=ACROSS, Pane_width=PANE[0], Pane_height=PANE[1], Side_width=SIDE, Bar_width=BAR)
    out.append(dict(name='upper sash', group='Window sash', set=dict(sash, Panes_high=UPPER, Bottom_width=MEET, Top_width=TOP, Seed=3), mat=look, at=frame(X, Y, (0, .0190, LOW_H - MEET + .0010)))); outdoors(out[-1], .0190); out.append(dict(name='lower sash frame', group='Window sash', set=dict(sash, Panes_high=LOWER, Bottom_width=BOTTOM, Top_width=MEET, Seed=8), mat=look, at=frame(X, Y, (0, -.0190, .0010)), on='lower sash')); outdoors(out[-1], -.0190)
    for s, n in ((-1, 'left'), (1, 'right')):   # the frame, then the strips that hold the sashes in
        out.append(outdoors(board(f'{n} side of the frame', h + .02, WALL, T, (0, 0, -s), Y, (s * (w + T / 2), 0, h / 2 - .01), 11, 'Half-weathered pine', detail='Standard'), -.002)); out.append(board(f'{n} inside strip', h - .001, .0185, .012, (0, 0, -s), Y, (s * (w - .006), -.0472, h / 2), 21, Edge_radius=.003)); out.append(board(f'{n} outside strip', h - .001, .0185, .012, (0, 0, -s), Y, (s * (w - .006), .0472, h / 2), 21, 'Weathered pine', Edge_radius=.003))
        out.append(board(f'{n} inside trim', h + .012, .085, .019, (0, 0, -s), (s, 0, 0), (s * (w + .006 + .0425), -d - .0095, h / 2 + .006 - .001), 41, Edge_radius=.003)); out.append(board(f'{n} outside trim', h + .03, .085, .019, (0, 0, -s), (s, 0, 0), (s * (w + .006 + .0425), d + .0095, h / 2 - .009), 51, 'Weathered pine', Edge_radius=.003))
    out.append(outdoors(board('top of the frame', WIDE + 2 * T, WALL, T, X, Y, (0, 0, h + T / 2), 15, 'Half-weathered pine', detail='Standard'), .030)); out.append(board('top inside strip', WIDE - .025, .0185, .012, X, Y, (0, -.0472, h - .006), 25, Edge_radius=.003)); out.append(board('top outside strip', WIDE - .025, .0185, .012, X, Y, (0, .0472, h - .006), 25, 'Weathered pine', Edge_radius=.003))
    out.append(board('top inside trim', WIDE + .25, .095, .022, X, Z, (0, -d - .011, h + .0125 + .0475), 45, Edge_radius=.003)); out.append(board('top outside trim', WIDE + .25, .095, .022, X, Z, (0, d + .011, h + .0125 + .0475), 45, 'Weathered pine', Edge_radius=.003))
    a = math.radians(-7); out.append(board('sill', WIDE + .20, .150, .042, X, (0, math.cos(a), math.sin(a)), (0, d - .040, -.0325), 65, 'Weathered pine', Edge_radius=.005, Edge_wear=.8))   # it slopes so that rain runs off
    out.append(board('inside shelf', WIDE + .27, .092, .024, X, Y, (0, -d - .012, -.0125), 75, Edge_radius=.006, Edge_wear=.8)); out.append(board('trim under the shelf', WIDE + .18, .075, .018, X, Z, (0, -d - .009, -.0625), 85, Edge_radius=.003)); return out
