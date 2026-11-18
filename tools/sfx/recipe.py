# Which free (CC0) recording plays for each game sound, and how it is cut.
# key: list of variants; a variant is a list of layers (src, start, dur, gain_db[, delay])
#   src   file name inside the downloaded packs (see SOURCES.md), found by name
#   start seconds into the file (leading silence is trimmed after the cut)
#   dur   seconds to keep (None = to the end); cut sounds get a short fade-out
#   gain  dB after peak-normalising the variant to -1 dBFS
#   delay seconds before this layer starts (for sounds built from two recordings)
L = lambda *a: [a]          # one variant made of one layer

R = {
  # box handling
  'crinkle':       [L('cards-pack-take-out-1.ogg', 0, 0.22, -9), L('cards-pack-take-out-2.ogg', 0, 0.22, -9)],
  'film_off':      [L('cards-pack-open-2.ogg', 0, None, -6)],
  'tear':          [L('cards-pack-open-1.ogg', 0, None, -6), L('card-shove-2.ogg', 0, None, -7), L('card-shove-3.ogg', 0, None, -7)],
  'open':          [L('maximize_004.ogg', 0, None, -8)],
  'grab_perfect':  [L('confirmation_002.ogg', 0, None, -8)],
  'grab':          [L('pluck_002.ogg', 0, None, -8)],
  'eat':           [L('crunch.3.ogg', 0.15, 0.32, -6), L('crunch.4.ogg', 0.1, 0.3, -6), L('crunchybite.ogg', 0, 0.3, -6)],
  'miss':          [L('error_006.ogg', 0, None, -8)],
  'tier':          [L('Rise01.aif', 0, None, -9)],
  'lucky':         [L('Coin01.aif', 0, None, -9)],
  'speed':         [L('Rise02.aif', 0, None, -9)],
  'dare':          [L('glass_001.ogg', 0, None, -9)],
  'toss':          [L('whoosh2_0.wav', 0, 0.9, -6)],
  'thud':          [L('bfh1_hit_02.ogg', 0, None, -4)],
  'box_land':      [L('bfh1_wood_hit_02.ogg', 0, None, -8)],
  'cover':         [L('swish-3.wav', 0, None, -6)],
  'uncover':       [L('swish-5.wav', 0, None, -7)],
  'decoy_drop':    [L('dropLeather.ogg', 0, None, -6)],
  'hide_btn_hi':   [L('switch_002.ogg', 0, None, -10)],
  'hide_btn_lo':   [L('switch_005.ogg', 0, None, -10)],
  'pizza_shove':   [L('card-shove-1.ogg', 0, None, -5)],
  'postit_fly':    [L('bookFlip2.ogg', 0, None, -6)],
  'postit_poke':   [L('card-place-2.ogg', 0, None, -8)],
  # fridge and flow
  'fridge_open':   [L('doorOpen_2.ogg', 0, None, -5)],
  'hum':           [L('amb_fridge_loop_1.wav', 0, None, -14)],
  'ready':         [L('toggle_002.ogg', 0, None, -8)],
  'go':            [L('confirmation_004.ogg', 0, None, -7)],
  'count':         [L('tick_002.ogg', 0, None, -6)],
  'count_last':    [L('bong_001.ogg', 0, None, -6)],
  'fever':         [L('Rise04.aif', 0, None, -8)],
  'iris_close':    [L('minimize_004.ogg', 0, None, -10)],
  'iris_open':     [L('maximize_005.ogg', 0, None, -10)],
  'coach':         [L('question_003.ogg', 0, None, -11)],
  'tut_page':      [L('bookFlip3.ogg', 0, None, -8)],
  'yay':           [L('jingles_STEEL09.ogg', 0, None, -7)],
  'unlock':        [L('jingles_STEEL04.ogg', 0, None, -7)],
  'toggle':        [L('toggle_001.ogg', 0, None, -9)],
  'talk':          [L('select_003.ogg', 0, None, -14), L('select_004.ogg', 0, None, -14), L('select_005.ogg', 0, None, -14)],
  # patrol
  'step':          [L('hard-footstep1.wav', 0, None, -2), L('hard-footstep2.wav', 0, None, -2), L('hard-footstep3.wav', 0, None, -2)],
  'creak':         [L('creak2.ogg', 0, None, -6)],
  'heartbeat':     [L('heartbeat_slow_0.wav', 0, 0.6, -2)],
  'watch':         [L('FX02.aif', 0, None, -10)],
  'recheck':       [L('question_004.ogg', 0, None, -9)],
  'feint':         [L('whoosh2_0.wav', 0, 0.9, -10)],
  'feint_slam':    [L('doorClose_3.ogg', 0, None, -2)],
  'near_miss':     [L('cloth3.ogg', 0, None, -6)],
  'fizzle':        [L('confirmation_001.ogg', 0, None, -9)],
  'late_wake':     [L('question_001.ogg', 0, None, -8)],
  'caught':        [[('imp_3.mp3', 2.85, 0.8, -3, 0), ('horror_effect1.wav', 0, 1.7, -12, 0.05)]],
  'swat':          [L('slap2.wav', 0, None, -4)],
  # rage and nightmare
  'cutin':         [L('card-fan-1.ogg', 0, None, -6)],
  'rage':          [L('Downer01.aif', 0, None, -6)],
  'alarm':         [L('alarm.ogg', 0, None, -9)],
  'nightmare':     [L('horror_effect2.wav', 0, 2.4, -6)],
  'nm_max':        [L('imp_3.mp3', 2.85, 0.8, -5)],
  'melt':          [L('death.wav', 0, None, -8)],
  # results
  'end_good':      [L('jingles_STEEL02.ogg', 0, None, -7)],
  'end_sad':       [L('jingles_SAX07.ogg', 0, None, -7)],
  'result_slam':   [L('bookClose.ogg', 0, None, -5)],
  'score_tick':    [L('chip-lay-1.ogg', 0, None, -12)],
  'grade_hi':      [[('bookPlace2.ogg', 0, None, -5, 0), ('Rise03.aif', 0, None, -10, 0.03)]],
  'grade_mid':     [[('bookPlace2.ogg', 0, None, -5, 0), ('confirmation_003.ogg', 0, None, -10, 0.03)]],
  'grade_lo':      [[('bookPlace2.ogg', 0, None, -5, 0), ('error_005.ogg', 0, None, -10, 0.03)]],
  'nm_bonus':      [L('glass_004.ogg', 0, None, -10)],
  'rank_up':       [L('Rise03.aif', 0, None, -9)],
}
