"""Every dimension, in mm. One place, used by CAD, checks, mass table and drawings. Revision 5 (2026-12-29): 850 mm wand, 200 mm tip, pad 370 inside the rim.
Names follow the parts table. SPEC = given; MINE = not given, chosen here and reported."""
import math
# ---- cup. z=0 is the metal rim, +z goes into the cup
CUP_OD, CUP_ID, CUP_L = 127.0, 120.65, 609.6                 # SPEC, uncut 24 in tube
DEPTH, POST_L, BOARD_T, BOARD_D = 370.0, 238.0, 1.6, 98.0    # pad face; pad face to base board. The board stays at 608, so the tube, foam and end parts do not change
PLATE_T = 3.175                                              # SPEC
PAD_D, PAD_T, PRESS = 16.0, 24.0, 4.0                        # hollow cap, no metal; it is its own spring. Press 4 since 2026-12-29 (3 before): cold shrinkage uses up about 2 and up to 3, see package-src/code/circuit/cold_press.py
PAD_WALL, PAD_FACE, PAD_WEB = 1.0, 2.0, 1.5                  # cap side wall, face, rear web
PSL_L, PSL_WALL, PSL_SOCK, PSL_OD = 50.0, 1.0, 20.0, 18.0   # pad sleeve: hollow resistive PEEK between the pad and the post, with a bare socket over the post tube
POST_OD, POST_ID = 15.875, 12.7
POST_TUBE_L = POST_L - PAD_T - PSL_L
CONE_D, CONE_L, SOCKET_D, SOCKET_H = 50.0, 38.0, 40.0, 12.0
CLIP_LEG, CLIP_T, CLIP_W = 20.0, 3.0, 25.0                   # SPEC angle-clip 20 x 20 x 3 x 25
CLIP_ANG = (30, 150, 270); BOARD_ANG = (90, 210, 330)        # MINE
CLIP_RO = math.sqrt((CUP_ID/2)**2 - (CLIP_W/2)**2) - .005    # a flat leg in a round bore bears on its two edges
CLIP_Z, CLIP_HR, BOARD_HR = CUP_L - 12.0, 47.0, 40.0         # wall screw height, end-plate screw circle, board screw circle
FOAM_ID, FOAM_Z0, FOAM_Z1 = 82.4, 90.0, DEPTH + POST_L      # SPEC; outside is the bore
# ---- mouth
FLARE_ID, FLARE_L, OVERLAP, COLLAR_T, COLLAR_BORE = 180.0, 60.0, 60.0, 3.5, 127.9
LIP_R, LIP_L = CUP_ID/2 - 1.0, 4.0
SEAT_D, SEAT_H = 188.0, 4.5                                  # MINE: 4.5 deep keeps the surface path at 147
GUIDE_OD, GUIDE_L, THROAT_ID, GUIDE_T, THROAT_L = 118.0, 140.0, 24.0, 3.0, 20.0
PETAL_T, PETAL_D, PETAL_HOLE, PETAL_N, SLIT_R = 0.5, 187.4, 8.0, 12, 84.0
KEEPER_ID, KEEPER_T = 176.0, 3.5
# ---- latch (all sizes MINE): the rear of the guide is slit into six spring fingers with an inward bump; they ring the rod and center it
FINGER_N, FINGER_Z0, FINGER_T, SLIT_W, SLIT_A0 = 6, 120.0, 2.0, 2.0, 15.0
BUMP_ID, BUMP_Z0, BUMP_Z1, BUMP_RAMP0 = 17.0, 155.0, 160.0, 147.0
RIDGE_D, RIDGE_FLAT, RAMP_OUT, RAMP_IN = 19.0, 2.0, 50.0, 30.0   # ramp angles from the rod axis
BAND_Z0, BAND_L = -53.0, 30.0                                # black seat band, world z when seated: just behind the petals; set the final place on the mock-up
STANDOFF_D, STANDOFF_L = 11.3, 30.0                          # SPEC about 1 cm2, 30 long
LAMP = (110.0, 70.0, 45.0); HOOD_L, HOOD_OD, HOOD_ID = 40.0, 28.0, 23.0
# ---- wand. Local z=0 is the tip face, -z goes back to the glove
W_OD, W_ID, TIP_L, TIP_WALL, TIP_STEM = 15.875, 12.7, 200.0, 1.0, 25.0   # stem 25 MINE: a longer tip needs a longer joint
EXPOSED, IN_GRIP = 650.0, 60.0
GRIP_OD, GRIP_ID, GRIP_L = 38.1, 31.75, 200.0                # ID MINE
GUARD_D, GUARD_T, GROOVE = 100.0, 8.0, 6.0                   # groove that takes the grip end, MINE
LEAD_OD, LEAD_TOTAL = 17.5, 1100.0
CLIP_SL, CLIP_SOD, CLIP_SID = 350.0, 19.05, 15.875
LEAD_L = LEAD_TOTAL - CLIP_SL                                # outside the grip
RES_L, RES_H, N_ROD, N_CLIP, N_POST = 52.8, 8.6, 9, 6, 3                   # rod: six 100 megohm and three 200 megohm, the 200s second to fourth from the grip
# ---- derived
TIP_SEAT = DEPTH + PRESS                                     # tip face, world z, when clicked in
RIDGE_DZ = (RIDGE_D/2 - W_OD/2)
def ridge_len(): return RIDGE_DZ/math.tan(math.radians(RAMP_OUT)) + RIDGE_FLAT + RIDGE_DZ/math.tan(math.radians(RAMP_IN))
RIDGE_Z = BUMP_Z1 - (BUMP_ID/2 - W_OD/2)/math.tan(math.radians(RAMP_OUT)) - TIP_SEAT   # rear end of ridge, wand local: rear ramp rests on the bump corner
BAND_REAR = BAND_Z0 - TIP_SEAT
# densities, g/cm3, flight materials
RHO = dict(al=2.70, g10=1.85, peek=1.32, silicone=1.35, cfpeek=1.40, polyimide=1.42, foam=0.080, lead=1.35, ceramic=3.0, steel=7.9)
ROD_MASS_RES = 4.0e-3                                        # kg per resistor, assumed
DWG = 'LGC'
NAMES = ('cup-shell','angle-clip','end-plate','base-board','post-tube','post-socket','contact-pad','aiming-cone','foam-lining','collar','centering-guide','dust-petals','petal-keeper','pad-sleeve',None,'mount-standoff','lamp-box','lamp-hood','rod-tube','resistive-tip','guard-disc','grip','latch-ridge','clip-sleeve','lead')
LGC = {k: f'{DWG}-{101+i}' for i, k in enumerate(NAMES) if k}   # 115 is not used
