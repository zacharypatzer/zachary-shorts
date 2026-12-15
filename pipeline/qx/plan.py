# December 2026 boost (built Dec 2, 2026): extra quick-hook Shorts while Facebook is limited.
# Format = the 3 PM quick hook (his best slot on YouTube in Nov: ~94 avg views vs 46-68 for other slots).
# Songs = his top songs by views (q27/README.md + stats/README.md). Every cut uses a new hook and avoids
# the windows already used by the January 2027 cuts where possible.
# (id, slug, src, start line, end line, small hook, BIG HOOK, payoff)  payoff A/B/C as in q27/plan.py
X = [
 ('X01', 'remember_me_when_im_gone', 'R2', 'I gave it back a little worn', 'I just finished up my race', "I didn't leave early.", 'I FINISHED MY RACE.', 'C'),
 ('X02', 'take_a_number', 'R2', 'He pulled out a pocket watch', 'And that old outlaw tipped his hat', 'Death checked his watch.', 'MAMA WALKED IN.', 'A'),
 ('X03', 'living_in_the_echo', 'R2', 'My heart picks up the pace', 'Like my body knows this building', 'Lab day.', 'BODY REMEMBERS.', 'A'),
 ('X04', 'we_die_before_we_quit', 'R3', 'The monitors were my lifestyle', 'Where the ending should begin', 'The doctors whispered', 'NUMBERS ABOUT ME.', 'B'),
 ('X05', 'floor_of_shadows', 'R2', "I'm so charged I zap the railing", 'Then the doors slide open slowly', 'So nervous at chemo,', 'I ZAPPED THE RAILING.', 'A'),
 ('X06', 'lions_heart', 'R2', "And a night-shift nurse who's humming low", 'Nobody chose this fight', 'Nobody chose this fight.', 'LOOK WHO SHOWED UP.', 'C'),
 ('X07', 'my_word_wont_die', 'R2', 'Never been one for talking', 'Every step on the ground', "I don't make promises.", 'I KEEP THEM.', 'A'),
 ('X08', 'a_mile_an_hour', 'R3', "Leavin' footprints of gold", "Slow ain't stoppin'", 'I walk slow now', 'SO NOBODY WALKS ALONE.', 'B'),
 ('X09', 'beautiful_anyway', 'R2', 'The worn-out body, the fading light', 'They never saw the fire', 'They saw fading light.', 'I SAW THE FIRE.', 'C'),
 ('X10', 'i_live_on_through_you', 'R2', 'I live on through you', "You'll hear me in the laughter", "When I'm gone,", 'LISTEN FOR LAUGHTER.', 'C'),
 ('X11', 'light_one_let_it_go', 'R2', 'Mornings come slower than they used to', 'And a heart that never learned', 'My hand shakes', 'ON THE COFFEE CUP.', 'B'),
 ('X12', 'island_time', 'R2', "Now my feet can't feel the sand", 'Is a little piece of paradise', "Can't feel the sand.", 'STILL FEEL THE SUN.', 'A'),
 ('X13', 'dying_to_live', 'R2', 'So I took a look at my shadow', 'Then I looked at my family', 'I quit staring', 'AT THE CLOCK.', 'A'),
 ('X14', 'embrace_every_scar', 'R2', 'Some scars teach you what', 'Let the stitches do their work', 'My most stubborn scar', 'TAUGHT ME THE MOST.', 'A'),
 ('X15', 'remember_me_when_im_gone', 'R3', 'And hear me say I love you', 'I was never very far', 'Lost someone?', 'THEY\'RE CLOSE.', 'C'),
 ('X16', 'take_a_number', 'R3', "Guess you're the reason that I'm living", 'Truth is, friend, we all hold', 'Death made me', 'LIVE LIKE I MEAN IT.', 'A'),
 ('X17', 'living_in_the_echo', 'R2', 'Cold sweat down my neck', 'The walls start closing in', '4 years cancer-free.', 'STILL SWEATING.', 'B'),
 ('X18', 'we_die_before_we_quit', 'R3', 'Stage four on the chart', 'Defying every medical conjecture', 'They wrote Stage 4.', 'I WROTE A COMEBACK.', 'A'),
 ('X19', 'lions_heart', 'R3', 'And to the ones who went on ahead', "It's the love you gave away", 'Never about how long', 'THEY STAYED.', 'C'),
 ('X20', 'my_word_wont_die', 'R3', 'The treatment left its mark on me', 'And it still won\'t go to sleep', 'Acupuncture. Shock pads.', 'MY FEET STILL BURN.', 'B'),
 ('X21', 'a_mile_an_hour', 'R3', "Who's worth goin' through hell for?", 'A mile an hour...@2', "Who's worth going", 'THROUGH HELL FOR?', ['Find them.', 'HOLD THEM CLOSE.']),
 ('X22', 'beautiful_anyway', 'R3', 'I learned it the hard way', 'So I hold on too long', 'Tomorrow is a promise', 'NOBODY CAN KEEP.', 'B'),
 ('X23', 'i_live_on_through_you', 'R3', "Don't you waste a single minute", 'When the hard days come to find you', "Don't waste time", 'CRYING AT MY GATE.', 'A'),
 ('X24', 'light_one_let_it_go', 'R2', "I can't drive the miles", 'Some I wrote while learning', "Can't drive to you.", 'SO I SEND SONGS.', 'A'),
 ('X25', 'island_time', 'R2', 'Every wave says', 'Counting days in smiles', 'No calendar now.', 'I COUNT SMILES.', 'A'),
 ('X26', 'dying_to_live', 'R2', 'I was living to die', "Now I'm dying to live every hour", 'Living to die', 'WITH A WHITE FLAG.', 'B'),
 ('X27', 'embrace_every_scar', 'R2', 'So embrace every scar', "Wear 'em out in the open", 'Every scar says', 'HOW FAR I CAME.', 'B'),
 ('X28', 'floor_of_shadows', 'R3', 'The nurses did the best they could', 'Then they clock back in tomorrow', 'Nurses watched people fade.', 'THEN CAME BACK.', 'C'),
 ('X29', 'remember_me_when_im_gone', 'R3', 'Feel my arms around your shoulders', "That was never what I'd want", 'Grief this heavy?', 'THEY NEVER WANTED THAT.', 'C'),
]
E = [
 ('E01', 'we_die_before_we_quit', 'R2', 'Than let another innocent person', 'Refusing defeat', 'I prayed:', 'GIVE ME THEIR SICKNESS.', 'B'),
 ('E02', 'lions_heart', 'R3', 'You were lions too', 'And your song goes on', 'Lost someone to cancer?', 'THEY WERE LIONS TOO.', 'C'),
 ('E03', 'my_word_wont_die', 'R3', "It's been years since that screen door", "'Cause you're welcome to come in", 'Family behind a screen.', 'NOW THEY COME IN.', 'A'),
 ('E04', 'island_time', 'R3', 'So bring the whole ohana', "Someone's got a guitar", "Mama's recipe was", 'NEVER WRITTEN.', 'B'),
 ('E05', 'light_one_let_it_go', 'R3', 'Then another, then a hundred', 'But I know the light keeps traveling', 'How many mornings left?', 'NOBODY KNOWS.', ['The light', 'KEEPS TRAVELING.']),
 ('E06', 'dying_to_live', 'R3', "Don't promise them forever", 'Then I looked at my family', "Don't promise forever.", 'PROMISE THE FIGHT.', 'A'),
 ('E07', 'embrace_every_scar', 'R3', "So if you're smiling through it too", 'We can both put the smile down', 'Smiling through it too?', 'PUT IT DOWN HERE.', 'C'),
 ('E08', 'living_in_the_echo', 'R3', "The battle's over, but the alarm's still on", 'Four years clear', "The fight's over.", "THE ALARM ISN'T.", 'B'),
 ('E09', 'i_live_on_through_you', 'R2', 'So pull your chairs in close', 'I never had a fortune', 'Pull your chairs close.', 'BEFORE THE SUN SETS.', 'B'),
 ('E10', 'embrace_every_scar', 'R3', 'Maybe yours came from a surgeon', "It don't matter where you got", "Scars where no doctor's", 'EVER BEEN?', ["You're allowed", 'TO HEAL AGAIN.']),
 ('E11', 'beautiful_anyway', 'R3', 'And I say "I love you" every chance', 'No "I wish I would\'ve,"', 'Say "I love you"', 'TOO MUCH.', 'C'),
]
PAYOFF = {'A': ['That was 4 years ago.', 'STILL HERE.'], 'B': ["Stage 4 Hodgkin's.", '3 BELLS RUNG.'], 'C': ['Send this to someone', 'WHO NEEDS IT.']}
LEN = {'X': (10, 15.6), 'E': (10, 15.6)}
