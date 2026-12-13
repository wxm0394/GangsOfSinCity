from header_common import *
from header_dialogs import *
from header_operations import *
from header_parties import *
from header_item_modifiers import *
from header_skills import *
from header_triggers import *
from ID_troops import *
from ID_party_templates import *
from module_constants import *

dialogs = [
  [anyone, 'start', [
      (store_conversation_troop, '$g_talk_troop'),
      (store_conversation_agent, '$g_talk_agent'),
      (store_troop_faction, '$g_talk_troop_faction', '$g_talk_troop'),
      (call_script, 'script_troop_get_player_relation', '$g_talk_troop'),
      (assign, '$g_talk_troop_relation', reg0),
      (try_begin),
        (this_or_next|is_between, '$g_talk_troop', 'trp_village_1_elder', 'trp_merchants_end'),
        (is_between, '$g_talk_troop', 'trp_town_1_mayor', 'trp_village_1_elder'),
        (party_get_slot, '$g_talk_troop_relation', '$current_town', 26),
      (try_end),
      (store_relation, '$g_talk_troop_faction_relation', '$g_talk_troop_faction', 'fac_player_faction'),
      (assign, '$g_talk_troop_party', '$g_encountered_party'),
      (try_begin),
        (troop_slot_ge, '$g_talk_troop', 10, 1),
        (troop_get_slot, '$g_talk_troop_party', '$g_talk_troop', 10),
      (try_end),
      (store_current_hours, '$g_current_hours'),
      (troop_get_slot, '$g_talk_troop_last_talk_time', '$g_talk_troop', 4),
      (troop_set_slot, '$g_talk_troop', 4, '$g_current_hours'),
      (store_sub, '$g_time_since_last_talk', '$g_current_hours', '$g_talk_troop_last_talk_time'),
      (troop_get_slot, '$g_talk_troop_met', '$g_talk_troop', 5),
      (troop_set_slot, '$g_talk_troop', 5, 1),
      (try_begin),
        (call_script, 'script_party_calculate_strength', 'p_collective_enemy', 0),
        (assign, '$g_enemy_strength', reg0),
        (call_script, 'script_party_calculate_strength', 'p_main_party', 0),
        (assign, '$g_ally_strength', reg0),
        (store_mul, '$g_strength_ratio', '$g_ally_strength', 100),
        (val_div, '$g_strength_ratio', '$g_enemy_strength'),
      (try_end),
      (assign, '$g_comment_found', 0),
      (try_begin),
        (troop_is_hero, '$g_talk_troop'),
        (talk_info_show, 1),
        (call_script, 'script_setup_talk_info'),
      (try_end),
      (try_begin),
        (is_between, '$g_talk_troop', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (call_script, 'script_get_relevant_comment_to_s42'),
        (assign, '$g_comment_found', reg0),
      (try_end),
      (troop_get_type, reg65, '$g_talk_troop'),
      (try_begin),
        (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
        (str_store_string, 64, '@{reg65?my Lady:my Lord}'),
        (str_store_string, 65, '@{reg65?my Lady:my Lord}'),
        (str_store_string, 66, '@{reg65?My Lady:My Lord}'),
        (str_store_string, 67, '@{reg65?My Lady:My Lord}'),
      (else_try),
        (str_store_string, 64, '@{reg65?madame:sir}'),
        (str_store_string, 65, '@{reg65?madame:sir}'),
        (str_store_string, 66, '@{reg65?Madame:Sir}'),
        (str_store_string, 67, '@{reg65?Madame:Sir}'),
      (try_end),
      (eq, 1, 0),
    ], 'Warning: This line is never displayed. It is just for storing conversation variables.', 'close_window', []],

  [anyone, 'member_chat', [
      (store_conversation_troop, '$g_talk_troop'),
      (try_begin),
        (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
        (talk_info_show, 1),
        (call_script, 'script_setup_talk_info_companions'),
      (try_end),
      (troop_get_type, reg65, '$g_talk_troop'),
      (troop_get_type, reg65, '$g_talk_troop'),
      (try_begin),
        (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
        (str_store_string, 64, '@{reg65?my Lady:my Lord}'),
        (str_store_string, 65, '@{reg65?my Lady:my Lord}'),
        (str_store_string, 66, '@{reg65?My Lady:My Lord}'),
      (else_try),
        (str_store_string, 64, '@{reg65?madame:sir}'),
        (str_store_string, 65, '@{reg65?madame:sir}'),
        (str_store_string, 66, '@{reg65?Madame:Sir}'),
      (try_end),
      (eq, 1, 0),
    ], 'Warning: This line is never displayed. It is just for storing conversation variables.', 'close_window', []],

  [anyone, 'event_triggered', [
      (store_conversation_troop, '$g_talk_troop'),
      (try_begin),
        (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
        (talk_info_show, 1),
        (call_script, 'script_setup_talk_info_companions'),
      (try_end),
      (troop_get_type, reg65, '$g_talk_troop'),
      (try_begin),
        (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
        (str_store_string, 64, '@{reg65?my Lady:my Lord}'),
        (str_store_string, 65, '@{reg65?my Lady:my Lord}'),
        (str_store_string, 66, '@{reg65?My Lady:My Lord}'),
      (else_try),
        (str_store_string, 64, '@{reg65?madame:sir}'),
        (str_store_string, 65, '@{reg65?madame:sir}'),
        (str_store_string, 66, '@{reg65?Madame:Sir}'),
      (try_end),
      (eq, 1, 0),
    ], 'Warning: This line is never displayed. It is just for storing conversation variables.', 'close_window', []],

  [trp_ramun_the_slave_trader, 'start', [
      (troop_slot_eq, '$g_talk_troop', 80, 0),
    ], 'Good day to you, {young man/lassie}.', 'ramun_introduce_1', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_introduce_1', [], 'Forgive me, you look like a trader, but I see none of your merchandise.', 'ramun_introduce_2', [
      (troop_set_slot, '$g_talk_troop', 80, 1),
    ]],

  [trp_ramun_the_slave_trader|plyr, 'ramun_introduce_1', [], 'Never mind.', 'close_window', []],

  [trp_ramun_the_slave_trader, 'ramun_introduce_2', [], 'A trader? Oh, aye, I certainly am that. My merchandise is a bit different from most, however. It has to be fed and watered twice a day and tries to run away if I turn my back.', 'ramun_introduce_3', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_introduce_3', [], 'Livestock?', 'ramun_introduce_4', []],

  [trp_ramun_the_slave_trader, 'ramun_introduce_4', [], "Close enough. I like to call myself the man who keeps every boat on this ocean moving. Boats are driven by oars, you see, and oars need men to pull them or they stop. That's where I come in.", 'ramun_introduce_5', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_introduce_5', [], 'Galley slaves.', 'ramun_introduce_6', []],

  [trp_ramun_the_slave_trader, 'ramun_introduce_6', [], "Now you're catching on! A trading port like this couldn't survive without them. The ships lose a few hands on every voyage, so there's always a high demand. The captains come to me and they pay well.", 'ramun_introduce_7', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_introduce_7', [], 'Where do the slaves come from?', 'ramun_introduce_8', []],

  [trp_ramun_the_slave_trader, 'ramun_introduce_8', [], "Mostly I deal in convicted criminals bought from the authorities. Others are prisoners of war from various nations, brought to me because I offer the best prices. However, on occasion I'll buy from privateers and other . . . 'individuals'. You can't be picky about your suppliers in this line of work. You wouldn't happen to have any prisoners with you, would you?", 'ramun_introduce_9', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_introduce_9', [], 'Me? ', 'ramun_introduce_10', []],

  [trp_ramun_the_slave_trader, 'ramun_introduce_10', [], "Why not? If you intend to set foot outside this town, you're going to cross swords with someone sooner or later. And, God willing, you'll come out on top. Why not make some extra money off the whole thing? Take them alive, bring them back to me, and I'll pay you fifty yen for each head. Don't much care who they are or where they come from.", 'ramun_introduce_11', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_introduce_11', [], "Hmm. I'll think about it.", 'ramun_introduce_12', []],

  [trp_ramun_the_slave_trader, 'ramun_introduce_12', [], "Do think about it! There's a lot of silver to be made, no mistake. More than enough for the both of us.", 'close_window', []],

  [trp_ramun_the_slave_trader, 'start', [], 'Hello, {playername}.', 'ramun_talk', []],

  [trp_ramun_the_slave_trader, 'ramun_pre_talk', [], 'Anything else?', 'ramun_talk', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_talk', [
      (store_num_regular_prisoners, reg0),
      (ge, reg0, 1),
    ], "I've brought you some prisoners, Ramun. Would you like a look?", 'ramun_sell_prisoners', []],

  [trp_ramun_the_slave_trader, 'ramun_sell_prisoners', [], 'Let me see what you have...', 'ramun_sell_prisoners_2', [
      (change_screen_trade_prisoners),
    ]],

  [trp_ramun_the_slave_trader, 'ramun_sell_prisoners_2', [], 'A pleasure doing business with you.', 'close_window', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_talk', [
      (neg|troop_slot_ge, '$g_talk_troop', 80, 1),
    ], 'How do I take somebody as prisoner?', 'ramun_ask_about_capturing', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_talk', [
      (troop_slot_ge, '$g_talk_troop', 80, 1),
    ], 'Can you tell me again about capturing prisoners?', 'ramun_ask_about_capturing', [
      (troop_set_slot, '$g_talk_troop', 80, 2),
    ]],

  [trp_ramun_the_slave_trader, 'ramun_ask_about_capturing', [
      (neg|troop_slot_ge, '$g_talk_troop', 80, 1),
    ], "You're new to this, aren't you? Let me explain it in simple terms. The basic rule of taking someone prisoner is knocking him down with a blunt weapon, like a mace or a club, rather than cutting him open with a sword. That way he goes to sleep for a little while rather than bleeding to death, you see? I'm assuming you have a blunt weapon with you . . .", 'ramun_have_blunt_weapon', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_have_blunt_weapon', [], 'Of course.', 'ramun_have_blunt_weapon_yes', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_have_blunt_weapon', [], "As a matter of fact, I don't.", 'ramun_have_blunt_weapon_no', []],

  [trp_ramun_the_slave_trader, 'ramun_have_blunt_weapon_yes', [], "Good. Then all you need to do is beat the bugger down with your weapon, and when the fighting's over you clap him in irons. It's a bit different for nobles and such, they tend to be protected enough that it won't matter what kind of weapon you use, but your average rabble-rouser will bleed like a stuck pig if you get him with something sharp. I don't have many requirements in my merchandise, but I do insist they be breathing when I buy them.", 'ramun_ask_about_capturing_2', []],

  [trp_ramun_the_slave_trader, 'ramun_have_blunt_weapon_no', [], "No? Heh, well, this must be your lucky day. I've got an old club lying around that I was going to throw away. It a bit battered, but still good enough bash someone until he stops moving. Here, have it.", 'ramun_have_blunt_weapon_no_2', [
      (troop_add_item, 'trp_player', 'itm_club', 1),
    ]],

  [trp_ramun_the_slave_trader|plyr, 'ramun_have_blunt_weapon_no_2', [], 'Thanks, Ramun. Perhaps I may try my hand at it.', 'ramun_have_blunt_weapon_yes', []],

  [trp_ramun_the_slave_trader, 'ramun_ask_about_capturing', [], "Alright, I'll try and expain it again in simple terms. The basic rule of taking someone prisoner is knocking him down with a blunt weapon, like a mace or a club, rather than cutting him open with a sword. That way he goes to sleep for a little while rather than bleeding to death, you see? It's a bit different for nobles and such, they tend to be protected enough that it won't matter what kind of weapon you use, but your average rabble-rouser will bleed like a stuck pig if you get him with something sharp.", 'ramun_ask_about_capturing_2', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_ask_about_capturing_2', [], 'Alright, I think I understand. Anything else?', 'ramun_ask_about_capturing_3', []],

  [trp_ramun_the_slave_trader, 'ramun_ask_about_capturing_3', [], "Well, it's not as simple as all that. Blunt weapons don't do as much damage as sharp ones, so they won't bring your enemies down as quickly. And trust me, given the chance, most of the scum you run across would just as soon kill you as look at you, so don't expect any courtesy when you pull out a club instead of a sword. Moreover, having to drag prisoners to and fro will slow down your party, which is why some people simply set their prisoners free after the fighting's done. It's madness. How could anyone turn down all that silver, eh?", 'ramun_ask_about_capturing_4', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_ask_about_capturing_4', [], 'Is that everything?', 'ramun_ask_about_capturing_5', []],

  [trp_ramun_the_slave_trader, 'ramun_ask_about_capturing_5', [], "Just one final thing. Managing prisoners safely is not an easy thing to do, you could call it a skill in itself. If you want to capture a lot of prisoners, you should try and learn the tricks of it yourself, or you won't be able to hang on to a single man you catch.", 'ramun_ask_about_capturing_7', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_ask_about_capturing_7', [], "Thanks, I'll keep it in mind.", 'ramun_pre_talk', []],

  [trp_ramun_the_slave_trader|plyr, 'ramun_talk', [], "I'd better be going.", 'ramun_leave', []],

  [trp_ramun_the_slave_trader, 'ramun_leave', [], "Remember, any prisoners you've got, bring them to me. I'll pay you good silver for every one.", 'close_window', []],

  [131079, 'start', [
      (eq, '$talk_context', 2),
    ], 'Hey, mate! You seen any Chinpira around here?', 'manhunter_talk_b', []],

  [196615, 'manhunter_talk_b', [], 'Aye, they went that way.', 'manhunter_talk_b1', []],

  [131079, 'manhunter_talk_b1', [], 'I knew it! Come on, lads, lets go get these bastards! Thanks a lot, friend.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [196615, 'manhunter_talk_b', [], "No, haven't seen any lately.", 'manhunter_talk_b2', []],

  [131079, 'manhunter_talk_b2', [], "Bah. This place is hoachin' wi' them! Sooner or later we'll drive them out.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [393222, 'start', [
      (eq, '$talk_context', 2),
    ], 'Warning: This line should never be displayed.', 'looters_1', [
      (str_store_string, 11, "@Fuck you lookin' it, {mate/girlie}. Take a photae, it'll last longer."),
      (str_store_string, 12, "@Lucky for you, you caught me in a good mood. Ah'm no' gonnae jump oan yer heid efter ye go doon."),
      (str_store_string, 13, "@You startin oan me, ya pie? Want a doin', like? Square go! Haud ma jaiket!"),
      (store_random_in_range, ':var_0', 11, 14),
      (str_store_string_reg, 4, ':var_0'),
      (play_sound, 'snd_encounter_looters'),
    ]],

  [131078, 'looters_1', [], '{s4}', 'looters_2', []],

  [196614, 'looters_2', [
      (store_character_level, reg1, 'trp_player'),
      (neg|ge, reg1, 4),
    ], "You are fuckin gettin'it, son.", 'close_window', [
      (encounter_attack),
    ]],

  [196614, 'looters_2', [
      (store_character_level, reg1, 'trp_player'),
      (ge, reg1, 4),
    ], "Yer gonnae be washin' yer baws wi' a toothbrush, ya daftie!", 'close_window', [
      (encounter_attack),
    ]],

  [131089, 'start', [
      (eq, '$talk_context', 2),
      (agent_play_sound, '$g_talk_agent', 'snd_encounter_farmers'),
    ], "Look pal, we're only poor folk from the East End. We are returning from the market at Tennoji back to our dojo.", 'village_farmer_talk', [
      (party_get_slot, ':var_0', '$g_encountered_party', 5),
      (party_get_slot, ':var_1', '$g_encountered_party', 123),
      (party_get_slot, ':var_2', ':var_1', 121),
      (str_store_party_name, 11, ':var_1'),
      (str_store_party_name, 12, ':var_2'),
      (assign, reg1, 1),
      (try_begin),
        (party_slot_eq, ':var_0', 0, 4),
        (assign, reg1, 0),
      (try_end),
    ]],

  [anyone|plyr, 'village_farmer_talk', [], "We'll see how poor you are after I nick yer stuff, burgle yer dojo, live off yer taxes, and shag yer maw!", 'close_window', [
      (party_get_slot, ':var_0', '$g_encountered_party', 123),
      (party_get_slot, ':var_1', ':var_0', 121),
      (party_get_slot, ':var_2', ':var_0', 7),
      (call_script, 'script_change_player_relation_with_center', ':var_0', -4),
      (call_script, 'script_change_player_relation_with_center', ':var_1', -2),
      (call_script, 'script_change_player_relation_with_troop', ':var_2', -2),
      (store_relation, ':var_3', '$g_encountered_party_faction', 'fac_player_supporters_faction'),
      (try_begin),
        (gt, ':var_3', 0),
        (val_sub, ':var_3', 5),
      (try_end),
      (val_sub, ':var_3', 3),
      (call_script, 'script_set_player_relation_with_faction', '$g_encountered_party_faction', ':var_3'),
    ]],

  [anyone|plyr, 'village_farmer_talk', [], 'Fair enough, mate.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 3),
      (party_slot_eq, '$g_encountered_party', 0, 2),
      (party_get_num_companion_stacks, ':var_0', '$g_encountered_party'),
      (ge, ':var_0', 1),
      (party_stack_get_troop_id, ':var_1', '$g_encountered_party', 0),
      (eq, ':var_1', '$g_talk_troop'),
      (eq, '$talk_context', 0),
    ], "Whit is it, {playername}? Whit d'ye want?", 'member_castellan_talk', []],

  [anyone, 'member_castellan_pretalk', [], 'Anything else?', 'member_castellan_talk', []],

  [anyone|plyr, 'member_castellan_talk', [], 'I want to review the castle garrison.', 'member_review_castle_garrison', []],

  [anyone, 'member_review_castle_garrison', [], 'Of course. Here are our lists, let me know of any changes you require...', 'member_castellan_pretalk', [
      (change_screen_exchange_members, 0),
    ]],

  [anyone|plyr, 'member_castellan_talk', [], "Let's have a swatch at yur gear.", 'member_review_castellan_equipment', []],

  [anyone, 'member_review_castellan_equipment', [], "Very well, it's all here...", 'member_castellan_pretalk', [
      (change_screen_equip_other),
    ]],

  [anyone|plyr, 'member_castellan_talk', [], 'I want you to abandon the castle and join my party.', 'member_castellan_join', []],

  [anyone, 'member_castellan_join', [
      (party_can_join_party, '$g_encountered_party', 'p_main_party'),
    ], "I've grown quite fond of the place... But if it is your wish, {playername}, I'll come with you.", 'close_window', [
      (assign, '$g_move_heroes', 1),
      (call_script, 'script_party_add_party', 'p_main_party', '$g_encountered_party'),
      (party_clear, '$g_encountered_party'),
    ]],

  [anyone, 'member_castellan_join', [], "And where would we sleep? You're dragging a whole army with you, {playername}, there's no more room for all of us.", 'member_castellan_pretalk', []],

  [anyone|plyr, 'member_castellan_talk', [], '[Leave]', 'close_window', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 3),
      (neg|main_party_has_troop, '$g_talk_troop'),
      (eq, '$talk_context', 2),
    ], 'Do you want me to rejoin you?', 'close_window', []],

  [anyone, 'start', [
      (neg|main_party_has_troop, '$g_talk_troop'),
      (eq, '$g_encountered_party', 'p_four_ways_inn'),
    ], 'Do you want me to rejoin you?', 'close_window', []],

  [trp_kidnapped_girl, 'member_chat', [], 'Are we home yet?', 'kidnapped_girl_chat_1', []],

  [trp_kidnapped_girl|plyr, 'kidnapped_girl_chat_1', [], 'Not yet.', 'kidnapped_girl_chat_2', []],

  [trp_kidnapped_girl, 'kidnapped_girl_chat_2', [], "I can't wait to get back. I've missed my family so much, I'd give anything to see them again.", 'close_window', []],

  [anyone, 'member_chat', [
      (troop_slot_eq, '$g_talk_troop', 2, 4),
    ], '{playername}, when do you think we can reach our destination?', 'member_lady_1', []],

  [anyone|plyr, 'member_lady_1', [], 'We still have a long way ahead of us.', 'member_lady_2a', []],

  [anyone|plyr, 'member_lady_1', [], "Very soon. We're almost there.", 'member_lady_2b', []],

  [anyone, 'member_lady_2a', [], "Ah, I am going to enjoy the road for a while longer then. I won't complain. I find riding out in the open so much more pleasant than sitting in the castle all day. You know, I envy you. You can live like this all the time.", 'close_window', []],

  [anyone, 'member_lady_2b', [], "That's good news. Not that I don't like your company, but I did miss my little luxuries. Still I am sorry that I'll leave you soon. You must promise me, you'll come visit me when you can.", 'close_window', []],

  [anyone, 'member_chat', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
    ], 'Greetings, {playername}, my first and foremost vassal. I await your counsel.', 'supported_pretender_talk', []],

  [anyone, 'supported_pretender_pretalk', [], 'Anything else?', 'supported_pretender_talk', []],

  [anyone|plyr, 'supported_pretender_talk', [], 'What do you think about our progress so far?', 'pretender_progress', []],

  [anyone, 'pretender_progress', [
      (assign, reg11, 0),
      (assign, reg13, 0),
      (assign, reg14, 0),
      (assign, reg15, 0),
      (assign, reg21, 0),
      (assign, reg23, 0),
      (assign, reg24, 0),
      (assign, reg25, 0),
      (try_for_range, ':var_0', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (store_troop_faction, ':var_1', ':var_0'),
        (try_begin),
          (eq, ':var_1', 'fac_player_supporters_faction'),
          (neg|eq, ':var_0', 'trp_player'),
          (neg|eq, ':var_0', '$supported_pretender'),
          (val_add, reg11, 1),
        (else_try),
          (eq, ':var_1', '$supported_pretender_old_faction'),
          (neg|faction_slot_eq, '$supported_pretender_old_faction', 10, ':var_0'),
          (val_add, reg21, 1),
        (try_end),
      (try_end),
      (try_for_range, ':var_2', 'p_town_1', 'p_salt_mine'),
        (store_faction_of_party, ':var_3', ':var_2'),
        (try_begin),
          (eq, ':var_3', 'fac_player_supporters_faction'),
          (try_begin),
            (party_slot_eq, ':var_2', 0, 3),
            (val_add, reg13, 1),
          (else_try),
            (party_slot_eq, ':var_2', 0, 2),
            (val_add, reg14, 1),
          (else_try),
            (party_slot_eq, ':var_2', 0, 4),
            (val_add, reg15, 1),
          (try_end),
        (else_try),
          (eq, ':var_3', '$supported_pretender_old_faction'),
          (try_begin),
            (party_slot_eq, ':var_2', 0, 3),
            (val_add, reg23, 1),
          (else_try),
            (party_slot_eq, ':var_2', 0, 2),
            (val_add, reg24, 1),
          (else_try),
            (party_slot_eq, ':var_2', 0, 4),
            (val_add, reg25, 1),
          (try_end),
        (try_end),
      (try_end),
      (store_add, reg19, reg13, reg14),
      (val_add, reg19, reg15),
      (store_add, reg29, reg23, reg24),
      (val_add, reg29, reg25),
      (store_add, ':var_4', reg13, reg14),
      (val_add, ':var_4', reg11),
      (store_add, ':var_5', reg23, reg24),
      (val_add, ':var_5', reg21),
      (store_add, ':var_6', ':var_4', ':var_5'),
      (val_mul, ':var_4', 100),
      (store_div, ':var_7', ':var_4', ':var_6'),
      (try_begin),
        (neg|ge, ':var_7', 10),
        (str_store_string, 30, '@we have made very little progress so far'),
      (else_try),
        (neg|ge, ':var_7', 30),
        (str_store_string, 30, '@we have suceeded in gaining some ground, but we still have a long way to go'),
      (else_try),
        (neg|ge, ':var_7', 50),
        (str_store_string, 30, '@we have become a significant force, and we have an even chance of victory'),
      (else_try),
        (neg|ge, ':var_7', 75),
        (str_store_string, 30, '@we are winning the war, but our enemies are still holding on.'),
      (else_try),
        (str_store_string, 30, '@we are on the verge of victory. The remaining enemies pose no threat, but we still need to hunt them down.'),
      (try_end),
      (faction_get_slot, ':var_8', '$supported_pretender_old_faction', 10),
      (str_store_troop_name, 9, ':var_8'),
    ], "{reg11?We have {reg11} lords on our side:We have no lord with us yet}, whereas {reg21?{s9} still has {reg21} lords supporting him:{s9} has no loyal lords left}. {reg19?We control {reg13?{reg13} towns:} {reg14?{reg14} castles:} {reg15?and {reg15} villages:}:We don't control any settlements}, while {reg29?they have {reg23?{reg23} towns:} {reg24?{reg24} castles:} {reg25?and {reg25} villages:}:they have no remaining settlements}. Overall, {s30}.", 'pretender_progress_2', []],

  [anyone|plyr, 'pretender_progress_2', [], 'Then, we must keep fighting and rally our supporters!', 'supported_pretender_pretalk', []],

  [anyone|plyr, 'pretender_progress_2', [], 'It seems this rebellion is not going anywhere. We must give up.', 'pretender_quit_rebel_confirm', []],

  [anyone, 'pretender_quit_rebel_confirm', [], "{playername}, you can't abandon me now. Are you serious?", 'pretender_quit_rebel_confirm_2', []],

  [anyone|plyr, 'pretender_quit_rebel_confirm_2', [], "Indeed, I am. I can't support you any longer.", 'pretender_quit_rebel_confirm_3', []],

  [anyone|plyr, 'pretender_quit_rebel_confirm_2', [], 'I was jesting. I will fight for you until we succeed.', 'supported_pretender_pretalk', []],

  [anyone, 'pretender_quit_rebel_confirm_3', [], 'Are you absolutely sure? I will never forgive you if you abandon my cause.', 'pretender_quit_rebel_confirm_4', []],

  [anyone|plyr, 'pretender_quit_rebel_confirm_4', [], 'I am sure.', 'pretender_quit_rebel', []],

  [anyone|plyr, 'pretender_quit_rebel_confirm_4', [], 'Let me think about this some more.', 'supported_pretender_pretalk', []],

  [anyone, 'pretender_quit_rebel', [], 'So be it. Then my cause is lost. There is only one thing to do for me now. I will go from Osaka and never come back.', 'close_window', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (try_for_range, ':var_1', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (neg|eq, '$supported_pretender', ':var_1'),
        (store_troop_faction, ':var_2', ':var_1'),
        (eq, ':var_2', 'fac_player_supporters_faction'),
        (call_script, 'script_change_troop_faction', ':var_1', ':var_0'),
      (try_end),
      (troop_set_faction, '$g_talk_troop', 'fac_neutral'),
      (faction_set_slot, 'fac_player_supporters_faction', 10, 'trp_player'),
      (assign, ':var_3', 0),
      (try_for_range, ':var_4', 'p_town_1', 'p_salt_mine'),
        (store_faction_of_party, ':var_2', ':var_4'),
        (eq, ':var_2', 'fac_player_supporters_faction'),
        (assign, ':var_3', 1),
        (neg|party_slot_eq, ':var_4', 7, 'trp_player'),
        (call_script, 'script_give_center_to_lord', ':var_4', 'trp_player', 0),
      (try_end),
      (party_remove_members, 'p_main_party', '$supported_pretender', 1),
      (faction_set_slot, ':var_0', 60, 0),
      (assign, '$supported_pretender', 0),
      (try_begin),
        (eq, ':var_3', 1),
        (faction_set_color, 'fac_player_supporters_faction', 11184810),
      (else_try),
        (call_script, 'script_activate_deactivate_player_faction', -1),
      (try_end),
      (call_script, 'script_change_player_honor', -20),
      (call_script, 'script_fail_quest', 'qst_rebel_against_kingdom'),
      (call_script, 'script_end_quest', 'qst_rebel_against_kingdom'),
    ]],

  [anyone|plyr, 'supported_pretender_talk', [], '{reg65?My lady:My lord}, would you allow me to check out your equipment?', 'supported_pretender_equip', []],

  [anyone, 'supported_pretender_equip', [], "Very well, it's all here...", 'supported_pretender_pretalk', [
      (change_screen_equip_other),
    ]],

  [anyone|plyr, 'supported_pretender_talk', [], 'If it would please you, can you tell me about your skills?', 'pretneder_view_char_requested', []],

  [anyone, 'pretneder_view_char_requested', [], 'Well, all right.', 'supported_pretender_pretalk', [
      (change_screen_view_character),
    ]],

  [anyone|plyr, 'supported_pretender_talk', [], 'Let us keep going, {reg65?my lady:sir}.', 'close_window', []],

  [anyone, 'do_member_trade', [], 'Anything else?', 'member_talk', []],

  [anyone, 'member_chat', [
      (store_conversation_troop, '$g_talk_troop'),
      (troop_is_hero, '$g_talk_troop'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 130),
      (str_store_string, 5, ':var_0'),
    ], 'Yes, {s5}?', 'member_talk', []],

  [anyone|plyr, 'member_talk', [], 'Let me see your equipment.', 'member_trade', []],

  [anyone, 'member_trade', [], "Very well, it's all here...", 'do_member_trade', [
      (change_screen_equip_other),
    ]],

  [anyone, 'do_member_trade', [], 'Anything else?', 'member_talk', []],

  [anyone|plyr, 'member_talk', [], 'What can you tell me about your skills?', 'view_member_char_requested', []],

  [anyone, 'view_member_char_requested', [], 'All right, let me tell you...', 'do_member_view_char', [
      (change_screen_view_character),
    ]],

  [anyone|plyr, 'member_talk', [], 'We need to separate for a while.', 'member_separate', [
      (call_script, 'script_npc_morale', '$g_talk_troop'),
      (assign, '$npc_quit_morale', reg0),
    ]],

  [anyone, 'member_separate', [
      (gt, '$npc_quit_morale', 30),
    ], "Oh really? Well, I'm not just going to wait around here. I'm going to go to the towns to look for other work. Is that what you want?", 'member_separate_confirm', []],

  [anyone, 'member_separate', [], 'Well, actually, there was something I needed to tell you.', 'companion_quitting', [
      (assign, '$player_can_refuse_npc_quitting', 0),
      (assign, '$player_can_persuade_npc', 0),
    ]],

  [anyone|plyr, 'member_separate_confirm', [], "That's right. We need to part ways.", 'member_separate_yes', []],

  [anyone|plyr, 'member_separate_confirm', [], "No, I'd rather have you at my side.", 'do_member_trade', []],

  [anyone, 'member_separate_yes', [], "Well. I'll be off, then. Look me up if you need me.", 'close_window', [
      (troop_set_slot, '$g_talk_troop', 2, 0),
      (troop_set_slot, '$g_talk_troop', 82, 2),
      (remove_member_from_party, '$g_talk_troop'),
    ]],

  [anyone|plyr, 'member_talk', [], 'I want tae talk tae ye.', 'member_question', []],

  [anyone|plyr, 'member_talk', [], 'Never mind.', 'close_window', []],

  [anyone, 'member_question', [], 'Christ.  What is it now?', 'member_question_2', []],

  [anyone|plyr, 'member_question_2', [], 'How do you feel about me?', 'member_morale', []],

  [anyone|plyr, 'member_question_2', [], 'Who are you again?', 'member_background_recap', []],

  [anyone, 'member_morale', [
      (call_script, 'script_npc_morale', '$g_talk_troop'),
    ], '{s21}', 'do_member_trade', []],

  [anyone, 'member_background_recap', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 59),
      (str_store_party_name, 20, ':var_0'),
      (troop_get_slot, ':var_1', '$g_talk_troop', 60),
      (str_store_party_name, 21, ':var_1'),
      (troop_get_slot, ':var_2', '$g_talk_troop', 129),
      (str_store_string, 5, ':var_2'),
    ], '{s5}', 'member_background_recap_2', []],

  [anyone, 'member_background_recap_2', [
      (str_clear, 19),
      (troop_get_slot, ':var_0', '$g_talk_troop', 105),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'member_background_recap_3', []],

  [anyone, 'member_background_recap_3', [], 'Then I joined up with you.', 'do_member_trade', []],

  [anyone, 'do_member_view_char', [], 'Anything else?', 'member_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (eq, '$talk_context', 14),
      (main_party_has_troop, '$g_talk_troop'),
    ], "Let's leave whenever you are ready.", 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_eq, '$g_talk_troop', 2, 0),
      (troop_slot_eq, '$g_talk_troop', 81, 1),
    ], "Stop wasting my time. Maybe we'll meet again, but I hope not.", 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_eq, '$g_talk_troop', 2, 0),
      (eq, '$g_talk_troop_met', 0),
      (troop_get_slot, ':var_0', '$g_talk_troop', 101),
      (str_store_string, 5, ':var_0'),
      (str_store_party_name, 20, '$g_encountered_party'),
    ], '{s5}', 'companion_recruit_intro_response', [
      (troop_set_slot, '$g_talk_troop', 59, '$g_encountered_party'),
    ]],

  [anyone|plyr, 'companion_recruit_intro_response', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 102),
      (str_store_string, 6, ':var_0'),
    ], '{s6}', 'companion_recruit_backstory_a', []],

  [anyone|plyr, 'companion_recruit_intro_response', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 103),
      (str_store_string, 7, ':var_0'),
    ], '{s7}', 'close_window', []],

  [anyone, 'companion_recruit_backstory_a', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 104),
      (str_store_string, 5, ':var_0'),
      (str_store_string, 19, 'str_here_plus_space'),
      (str_store_party_name, 20, '$g_encountered_party'),
    ], '{s5}', 'companion_recruit_backstory_b', []],

  [anyone, 'companion_recruit_backstory_b', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 105),
      (str_store_string, 5, ':var_0'),
      (str_store_party_name, 20, '$g_encountered_party'),
    ], '{s5}', 'companion_recruit_backstory_c', []],

  [anyone, 'companion_recruit_backstory_c', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 106),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_recruit_backstory_response', []],

  [anyone|plyr, 'companion_recruit_backstory_response', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 108),
      (str_store_string, 6, ':var_0'),
    ], '{s6}', 'companion_recruit_signup', []],

  [anyone|plyr, 'companion_recruit_backstory_response', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 109),
      (str_store_string, 7, ':var_0'),
    ], '{s7}', 'close_window', []],

  [anyone, 'companion_recruit_signup', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 110),
      (str_store_string, 5, ':var_0'),
      (str_store_party_name, 20, '$g_encountered_party'),
    ], '{s5}', 'companion_recruit_signup_b', []],

  [anyone, 'companion_recruit_signup_b', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 111),
      (troop_get_slot, reg3, '$g_talk_troop', 132),
      (str_store_string, 5, ':var_0'),
      (str_store_party_name, 20, '$g_encountered_party'),
    ], '{s5}', 'companion_recruit_signup_response', []],

  [anyone|plyr, 'companion_recruit_signup_response', [
      (neg|hero_can_join, 'p_main_party'),
    ], "Unfortunately, I can't take on any more hands in my party right now.", 'close_window', []],

  [anyone|plyr, 'companion_recruit_signup_response', [
      (hero_can_join, 'p_main_party'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 112),
      (str_store_string, 6, ':var_0'),
    ], '{s6}', 'companion_recruit_payment', []],

  [anyone|plyr, 'companion_recruit_signup_response', [
      (hero_can_join, 'p_main_party'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 113),
      (str_store_string, 7, ':var_0'),
    ], '{s7}', 'close_window', []],

  [266239, 'companion_recruit_payment', [
      (troop_slot_eq, '$g_talk_troop', 132, 0),
    ], '.', 'companion_recruit_signup_confirm', []],

  [anyone, 'companion_recruit_payment', [
      (store_sub, ':var_0', '$g_talk_troop', 'trp_npc1'),
      (store_add, ':var_1', 'str_npc1_payment', ':var_0'),
      (str_store_string, 5, ':var_1'),
      (troop_get_slot, reg3, '$g_talk_troop', 132),
      (str_store_party_name, 20, '$g_encountered_party'),
    ], '{s5}', 'companion_recruit_payment_response', []],

  [anyone|plyr, 'companion_recruit_payment_response', [
      (hero_can_join, 'p_main_party'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 132),
      (store_troop_gold, ':var_1', 'trp_player'),
      (ge, ':var_1', ':var_0'),
      (assign, reg3, ':var_0'),
      (store_sub, ':var_2', '$g_talk_troop', 'trp_npc1'),
      (store_add, ':var_3', 'str_npc1_payment_response', ':var_2'),
      (str_store_string, 6, ':var_3'),
    ], '{s6}', 'companion_recruit_signup_confirm', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 132),
      (gt, ':var_0', 0),
      (troop_remove_gold, 'trp_player', ':var_0'),
      (troop_set_slot, '$g_talk_troop', 132, 0),
    ]],

  [anyone|plyr, 'companion_recruit_payment_response', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 113),
      (str_store_string, 7, ':var_0'),
    ], 'No chance.  Ye can whitsle for it, ya dobber.', 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_eq, '$g_talk_troop', 2, 0),
      (troop_slot_eq, '$g_talk_troop', 80, 1),
      (troop_slot_eq, '$g_talk_troop', 82, 0),
    ], 'Awright mate.', 'companion_recruit_meet_again', [
      (troop_set_slot, '$g_talk_troop', 81, 1),
    ]],

  [anyone|plyr, 'companion_recruit_meet_again', [], 'Whit huv ye been up tae?', 'companion_recruit_backstory_delayed', []],

  [anyone|plyr, 'companion_recruit_meet_again', [], 'Cheerio.', 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_eq, '$g_talk_troop', 2, 0),
      (troop_slot_eq, '$g_talk_troop', 80, 0),
      (troop_slot_eq, '$g_talk_troop', 82, 0),
    ], 'Whit?', 'companion_recruit_secondchance', [
      (troop_set_slot, '$g_talk_troop', 81, 1),
    ]],

  [anyone|plyr, 'companion_recruit_secondchance', [], "Sorry aboot how I treated ye earlier. I'm bi-polar, mate.  Who are you again?", 'companion_recruit_backstory_b', []],

  [anyone|plyr, 'companion_recruit_secondchance', [], 'Never mind.', 'close_window', []],

  [anyone, 'companion_recruit_backstory_delayed', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 107),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_recruit_backstory_delayed_response', []],

  [anyone|plyr, 'companion_recruit_backstory_delayed_response', [], 'I might be able to use you in my gang.', 'companion_recruit_signup_b', []],

  [anyone|plyr, 'companion_recruit_backstory_delayed_response', [], "I'll let you know if I hear of anything.", 'close_window', []],

  [anyone, 'companion_recruit_signup_confirm', [], "Good stuff.  I'll just finish this pint and we'll get headed.", 'close_window', [
      (call_script, 'script_recruit_troop_as_companion', '$g_talk_troop'),
    ]],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_eq, '$g_talk_troop', 82, 4),
    ], "My offer to rejoin you still stands, if you'll have me.", 'companion_rehire', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_eq, '$g_talk_troop', 82, 1),
      (assign, ':var_0', 'str_battle_fate_1'),
      (store_random_in_range, ':var_1', 0, 5),
      (val_add, ':var_0', ':var_1'),
      (str_store_string, 6, ':var_0'),
      (troop_get_slot, ':var_2', '$g_talk_troop', 130),
      (str_store_string, 5, ':var_2'),
    ], "It is good to see you alive, {s5}! {s6}, I didnae ken if you'd been picked up by the polis, or got yur arse kicked, or ran away. I've been looking for ye everywhere. Will I get my gear together and rejoin your gang?", 'companion_rehire', [
      (troop_set_slot, '$g_talk_troop', 82, 4),
    ]],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_eq, '$g_talk_troop', 2, 0),
      (troop_slot_eq, '$g_talk_troop', 81, 0),
      (troop_slot_eq, '$g_talk_troop', 82, 3),
      (troop_get_slot, ':var_0', '$g_talk_troop', 125),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_rehire', [
      (troop_set_slot, '$g_talk_troop', 82, 4),
    ]],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_eq, '$g_talk_troop', 2, 0),
      (troop_slot_eq, '$g_talk_troop', 82, 2),
      (troop_get_slot, ':var_0', '$g_talk_troop', 130),
      (str_store_string, 21, ':var_0'),
      (troop_get_slot, ':var_1', '$g_talk_troop', 107),
      (str_store_string, 5, ':var_1'),
    ], 'It is good to see you, {s21}! To tell you the truth, I had hoped to run into you.', 'companion_was_dismissed', [
      (troop_set_slot, '$g_talk_troop', 82, 4),
    ]],

  [anyone, 'companion_was_dismissed', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 107),
      (str_store_string, 5, ':var_0'),
    ], '{s5}. Would you want me to rejoin your company?', 'companion_rehire', []],

  [anyone|plyr, 'companion_rehire', [
      (hero_can_join, 'p_main_party'),
    ], 'Awright then, mate!', 'companion_recruit_signup_confirm', []],

  [anyone|plyr, 'companion_rehire', [], 'Naw.', 'companion_rehire_refused', []],

  [anyone, 'companion_rehire_refused', [], 'Well... Fuck off then!', 'close_window', []],

  [anyone, 'event_triggered', [
      (faction_slot_eq, 'fac_player_supporters_faction', 10, '$g_talk_troop'),
      (ge, '$g_center_taken_by_player_faction', 0),
      (str_store_party_name, 1, '$g_center_taken_by_player_faction'),
    ], "{s1} doesn't have a Boss to run the streets. Who will I put in charge?", 'center_captured_lord_advice', []],

  [81919, 'center_captured_lord_advice', [
      (store_repeat_object, ':var_0'),
      (troop_slot_eq, ':var_0', 2, 2),
      (neg|eq, '$g_talk_troop', ':var_0'),
      (neg|eq, 'trp_player', ':var_0'),
      (store_troop_faction, ':var_1', ':var_0'),
      (eq, ':var_1', 'fac_player_supporters_faction'),
      (str_store_troop_name, 11, ':var_0'),
      (call_script, 'script_print_troop_owned_centers_in_numbers_to_s0', ':var_0'),
      (try_begin),
        (eq, reg0, 0),
        (str_store_string, 1, '@(no fiefs)'),
      (else_try),
        (str_store_string, 1, '@(fiefs: {s0})'),
      (try_end),
    ], '{s11}. {s1}', 'center_captured_lord_advice_2', [
      (store_repeat_object, '$temp'),
    ]],

  [anyone|plyr, 'center_captured_lord_advice', [
      (call_script, 'script_print_troop_owned_centers_in_numbers_to_s0', 'trp_player'),
      (str_store_party_name, 1, '$g_center_taken_by_player_faction'),
    ], '{s65}, I want to have {s1} for myself. (fiefs: {s0})', 'center_captured_lord_advice_2', [
      (assign, '$temp', 'trp_player'),
    ]],

  [anyone|plyr, 'center_captured_lord_advice', [
      (call_script, 'script_print_troop_owned_centers_in_numbers_to_s0', '$g_talk_troop'),
      (str_store_party_name, 1, '$g_center_taken_by_player_faction'),
    ], '{s66}, you should have {s1} for yourself. (fiefs: {s0})', 'center_captured_lord_advice_2', [
      (assign, '$temp', '$g_talk_troop'),
    ]],

  [anyone, 'center_captured_lord_advice_2', [], "Hmmm. All right, {playername}. You're not thick as mince, I suppose, and you can fight. {reg6?I:{reg7?You:{s11}}} will be the new Boss of {s1}.", 'close_window', [
      (assign, ':var_0', '$temp'),
      (call_script, 'script_calculate_troop_score_for_center', ':var_0', '$g_center_taken_by_player_faction'),
      (assign, ':var_1', reg0),
      (assign, ':var_2'),
      (try_for_range, ':var_3', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (store_troop_faction, ':var_4', ':var_3'),
        (eq, ':var_4', 'fac_player_supporters_faction'),
        (neg|eq, ':var_3', ':var_0'),
        (call_script, 'script_calculate_troop_score_for_center', ':var_3', '$g_center_taken_by_player_faction'),
        (assign, ':var_5', reg0),
        (gt, ':var_5', ':var_1'),
        (store_sub, ':var_6', ':var_5', ':var_1'),
        (store_random_in_range, ':var_7', 0, ':var_6'),
        (val_div, ':var_7', 1000),
        (gt, ':var_7', 0),
        (val_add, ':var_2', ':var_7'),
        (val_mul, ':var_7', -1),
        (call_script, 'script_change_player_relation_with_troop', ':var_3', ':var_7'),
      (try_end),
      (val_mul, ':var_2', 2),
      (val_div, ':var_2', 3),
      (val_add, ':var_2', 5),
      (try_begin),
        (neg|eq, ':var_0', 'trp_player'),
        (val_min, ':var_2', 30),
        (call_script, 'script_change_player_relation_with_troop', ':var_0', ':var_2'),
      (try_end),
      (call_script, 'script_give_center_to_lord', '$g_center_taken_by_player_faction', ':var_0', 0),
      (try_begin),
        (neg|eq, ':var_0', 'trp_player'),
        (call_script, 'script_cf_reinforce_party', '$g_center_taken_by_player_faction'),
        (call_script, 'script_cf_reinforce_party', '$g_center_taken_by_player_faction'),
      (try_end),
      (assign, reg6, 0),
      (assign, reg7, 0),
      (try_begin),
        (eq, '$temp', '$g_talk_troop'),
        (assign, reg6, 1),
      (else_try),
        (eq, '$temp', 'trp_player'),
        (assign, reg7, 1),
      (else_try),
        (str_store_troop_name, 11, '$temp'),
      (try_end),
      (str_store_party_name, 1, '$g_center_taken_by_player_faction'),
      (troop_get_type, reg3, '$temp'),
      (assign, '$g_center_taken_by_player_faction', -1),
    ]],

  [anyone, 'event_triggered', [
      (store_conversation_troop, '$map_talk_troop'),
      (eq, '$map_talk_troop', '$npc_is_quitting'),
      (troop_get_slot, ':var_0', '$map_talk_troop', 130),
      (str_store_string, 5, ':var_0'),
    ], '{s5} -- there is something I need to tell you.', 'companion_quitting', [
      (assign, '$npc_is_quitting', 0),
      (assign, '$player_can_persuade_npc', 1),
      (assign, '$player_can_refuse_npc_quitting', 1),
    ]],

  [anyone, 'companion_quitting', [
      (store_conversation_troop, '$map_talk_troop'),
      (troop_get_slot, ':var_0', '$map_talk_troop', 124),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_quitting_2', []],

  [anyone, 'companion_quitting_2', [
      (call_script, 'script_npc_morale', '$map_talk_troop'),
    ], 'To tell you the truth, {s21}', 'companion_quitting_response', []],

  [anyone|plyr, 'companion_quitting_response', [], 'Very well. Run along, then.', 'companion_quitting_yes', []],

  [anyone|plyr, 'companion_quitting_response', [
      (eq, '$player_can_persuade_npc', 1),
    ], 'What if I gave you extra Osaka Sake rations?', 'companion_quitting_persuasion', [
      (assign, '$player_can_persuade_npc', 0),
    ]],

  [anyone, 'companion_quitting_persuasion', [
      (store_random_in_range, ':var_0', -2, 13),
      (store_skill_level, ':var_1', 'skl_persuasion', 'trp_player'),
      (neg|gt, ':var_0', ':var_1'),
    ], 'Hm. When you put it like that, I suppose I can stay a while longer, see if things improve.', 'close_window', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 69),
      (val_div, ':var_0', 2),
      (troop_set_slot, '$map_talk_troop', 69, ':var_0'),
      (troop_get_slot, ':var_1', '$map_talk_troop', 77),
      (val_div, ':var_1', 2),
      (troop_set_slot, '$map_talk_troop', 77, ':var_1'),
    ]],

  [anyone, 'companion_quitting_persuasion', [], "I'm sorry, but I don't see your point. I am leaving whether you like it or not.", 'companion_quitting_response', []],

  [anyone|plyr, 'companion_quitting_response', [
      (eq, 1, 0),
      (eq, '$player_can_refuse_npc_quitting', 1),
    ], 'We kneecap grasses in this gang.', 'companion_quitting_no', []],

  [anyone, 'companion_quitting_no', [], 'Oh... Right... Seriously?', 'companion_quitting_no_confirm', []],

  [anyone|plyr, 'companion_quitting_no_confirm', [], "Aye, mate. You either leave this gang by goin' tae jail, or are carried away in an ambulance.", 'companion_quitting_no_confirmed', []],

  [anyone|plyr, 'companion_quitting_no_confirm', [], "Nah, I'm only joking. Run away hame tae yer mammy.", 'companion_quitting_yes', []],

  [anyone, 'companion_quitting_yes', [], 'Cheerio then, {playername}.', 'close_window', [
      (troop_set_slot, '$map_talk_troop', 82, 3),
      (call_script, 'script_retire_companion', '$map_talk_troop', 100),
    ]],

  [anyone, 'companion_quitting_no_confirmed', [], "Hm. I suppose I'm staying, then.", 'close_window', []],

  [anyone, 'event_triggered', [
      (store_conversation_troop, '$map_talk_troop'),
      (eq, '$map_talk_troop', '$npc_with_grievance'),
      (eq, '$npc_map_talk_context', 61),
      (try_begin),
        (eq, '$npc_grievance_slot', 61),
        (troop_get_slot, ':var_0', '$map_talk_troop', 116),
      (else_try),
        (troop_get_slot, ':var_0', '$map_talk_troop', 117),
      (try_end),
      (str_store_string, 21, '$npc_grievance_string'),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_objection_response', [
      (assign, '$npc_with_grievance', 0),
    ]],

  [anyone|plyr, 'companion_objection_response', [
      (eq, '$npc_praise_not_complaint', 1),
    ], 'Thanks, I appreciate your support.', 'close_window', [
      (troop_set_slot, '$map_talk_troop', '$npc_grievance_slot', 1),
    ]],

  [anyone|plyr, 'companion_objection_response', [
      (eq, '$npc_praise_not_complaint', 0),
    ], 'Aye, yur right. That was a bit evil, like...', 'close_window', [
      (troop_set_slot, '$map_talk_troop', '$npc_grievance_slot', 1),
    ]],

  [anyone|plyr, 'companion_objection_response', [
      (eq, '$npc_praise_not_complaint', 0),
    ], 'Shut the fuck up, ya nonce.', 'close_window', [
      (troop_set_slot, '$map_talk_troop', '$npc_grievance_slot', 2),
      (troop_get_slot, ':var_0', '$map_talk_troop', 69),
      (val_add, ':var_0', 10),
      (troop_set_slot, '$map_talk_troop', 69, ':var_0'),
    ]],

  [anyone, 'event_triggered', [
      (store_conversation_troop, '$map_talk_troop'),
      (eq, '$map_talk_troop', '$npc_with_personality_clash_2'),
      (eq, '$npc_map_talk_context', 74),
      (troop_get_slot, ':var_0', '$map_talk_troop', 120),
      (troop_get_slot, ':var_1', '$map_talk_troop', 73),
      (str_store_troop_name, 11, ':var_1'),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_personalityclash2_b', [
      (assign, '$npc_with_personality_clash_2', 0),
      (troop_get_slot, ':var_0', '$map_talk_troop', 77),
      (val_add, ':var_0', 5),
      (troop_set_slot, '$map_talk_troop', 77, ':var_0'),
    ]],

  [anyone, 'companion_personalityclash2_b', [], '{s5}', 'companion_personalityclash2_response', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 121),
      (troop_get_slot, ':var_1', '$map_talk_troop', 73),
      (str_store_troop_name, 11, ':var_1'),
      (str_store_string, 5, ':var_0'),
    ]],

  [anyone|plyr, 'companion_personalityclash2_response', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 73),
      (str_store_troop_name, 11, ':var_0'),
      (troop_get_type, reg11, ':var_0'),
    ], "{s11} is a valuable member of this Young Team. Stop startin' fights with {reg11?her:him}.", 'close_window', [
      (troop_set_slot, '$map_talk_troop', 74, 1),
    ]],

  [anyone|plyr, 'companion_personalityclash2_response', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 73),
      (str_store_troop_name, 11, ':var_0'),
      (troop_get_type, reg11, ':var_0'),
    ], 'Tell {s11} you have my support in this, and {reg11?she:he} should shut the fuck up.', 'close_window', [
      (troop_set_slot, '$map_talk_troop', 74, 2),
    ]],

  [anyone|plyr, 'companion_personalityclash2_response', [], 'You are boring the tits off me.', 'close_window', [
      (troop_set_slot, '$map_talk_troop', 74, 3),
    ]],

  [anyone, 'event_triggered', [
      (store_conversation_troop, '$map_talk_troop'),
      (eq, '$map_talk_troop', '$npc_with_personality_clash'),
      (eq, '$npc_map_talk_context', 72),
      (troop_get_slot, ':var_0', '$map_talk_troop', 118),
      (troop_get_slot, ':var_1', '$map_talk_troop', 71),
      (str_store_troop_name, 11, ':var_1'),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_personalityclash_b', [
      (assign, '$npc_with_personality_clash', 0),
      (troop_get_slot, ':var_0', '$map_talk_troop', 77),
      (val_add, ':var_0', 5),
      (troop_set_slot, '$map_talk_troop', 77, ':var_0'),
    ]],

  [anyone, 'companion_personalityclash_b', [], '{s5}', 'companion_personalityclash_response', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 119),
      (troop_get_slot, ':var_1', '$map_talk_troop', 71),
      (str_store_troop_name, 11, ':var_1'),
      (str_store_string, 5, ':var_0'),
    ]],

  [anyone|plyr, 'companion_personalityclash_response', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 71),
      (str_store_troop_name, 11, ':var_0'),
      (troop_get_type, reg11, ':var_0'),
    ], "{s11} is a capable member of this Young Team. Stop startin' fights with {reg11?her:him}.", 'close_window', [
      (troop_set_slot, '$map_talk_troop', 72, 1),
    ]],

  [anyone|plyr, 'companion_personalityclash_response', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 71),
      (str_store_troop_name, 11, ':var_0'),
      (troop_get_type, reg11, ':var_0'),
    ], 'Tell {s11} you have my support in this, and {reg11?she:he} should keep that big trap shut.', 'close_window', [
      (troop_set_slot, '$map_talk_troop', 72, 2),
    ]],

  [anyone|plyr, 'companion_personalityclash_response', [], '...bored now. Cheerio.', 'close_window', [
      (troop_set_slot, '$map_talk_troop', 72, 3),
    ]],

  [anyone, 'event_triggered', [
      (eq, '$npc_map_talk_context', 76),
      (store_conversation_troop, '$map_talk_troop'),
      (eq, '$map_talk_troop', '$npc_with_personality_match'),
      (troop_get_slot, ':var_0', '$map_talk_troop', 122),
      (troop_get_slot, ':var_1', '$map_talk_troop', 75),
      (str_store_troop_name, 11, ':var_1'),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_personalitymatch_b', [
      (assign, '$npc_with_personality_match', 0),
    ]],

  [anyone, 'companion_personalitymatch_b', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 123),
      (troop_get_slot, ':var_1', '$map_talk_troop', 75),
      (str_store_troop_name, 11, ':var_1'),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_personalitymatch_response', []],

  [anyone|plyr, 'companion_personalitymatch_response', [], 'Whatever.', 'close_window', [
      (troop_set_slot, '$map_talk_troop', 76, 1),
    ]],

  [anyone, 'event_triggered', [
      (eq, '$npc_map_talk_context', 60),
      (store_conversation_troop, '$map_talk_troop'),
      (troop_get_slot, ':var_0', '$map_talk_troop', 126),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_home_description', [
      (troop_set_slot, '$map_talk_troop', 78, 1),
    ]],

  [anyone|plyr, 'companion_home_description', [], 'Eh?  Whit?', 'companion_home_description_2', []],

  [anyone|plyr, 'companion_home_description', [], "I'm kind of busy, mate.  Fighting battles and that, you know?  I'll read your memoirs some other time.", 'close_window', []],

  [anyone|plyr, 'companion_home_description', [], '...Fascinating stuff. Now shut it.', 'close_window', [
      (assign, '$disable_local_histories', 1),
    ]],

  [anyone, 'companion_home_description_2', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 127),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'companion_home_description_3', []],

  [anyone, 'companion_home_description_3', [
      (troop_get_slot, ':var_0', '$map_talk_troop', 128),
      (str_store_string, 5, ':var_0'),
    ], '{s5}', 'close_window', []],

  [anyone, 'event_triggered', [
      (eq, '$talk_context', 15),
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (str_store_faction_name, 3, ':var_0'),
      (str_store_string, 6, "@{playername}, when we started our long walk, few people had the courage to support me. And fewer still would be willing to put their lives at risk for my cause. But you didn't hesitate for a moment in throwing yourself at my enemies. We have gone through a lot together, and there were times I came close to losing all hope. But with God's help, we prevailed. It is now time for me to leave your company and take what's rightfully mine. From now on, I will carry out the great responsibility of ruling {s3}. There still lie many challanges ahead and I count on your help in overcoming those. And of course, you will always remain as my foremost vassal."),
    ], '{s6}', 'rebel_thanks_answer', [
      (call_script, 'script_end_quest', 'qst_rebel_against_kingdom'),
    ]],

  [anyone|plyr, 'rebel_thanks_answer', [], 'It was an honour to fight for your cause, {reg65?madame:my lord}.', 'rebel_thanks_answer_2', []],

  [anyone|plyr, 'rebel_thanks_answer', [], 'You will always have my loyal support, {reg65?my lady:sir}.', 'rebel_thanks_answer_2', []],

  [anyone, 'rebel_thanks_answer_2', [], "I will miss living this life of adventure with you, but my duties await me. So... farewell for now, {playername}. I hope I'll see you again soon.", 'close_window', []],

  [anyone, 'event_triggered', [], 'Sorry -- just talking to myself [ERROR]', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 7),
    ], 'Whit?', 'player_siege_castle_commander_1', []],

  [anyone|plyr, 'player_siege_castle_commander_1', [], "Give it up, mate.  Can ye no' see yer beat?", 'player_siege_ask_surrender', []],

  [anyone|plyr, 'player_siege_castle_commander_1', [], 'Nothing. Just wanted to check out yer gear before ah kill ye.', 'close_window', []],

  [anyone, 'player_siege_ask_surrender', [
      (neg|ge, '$g_enemy_strength', 100),
      (store_mul, ':var_0', '$g_enemy_strength', 5),
      (ge, '$g_ally_strength', ':var_0'),
    ], 'Well, mebbe... Do you promise not to kill us all?', 'player_siege_ask_surrender_treatment', []],

  [anyone, 'player_siege_ask_surrender', [
      (neg|ge, '$g_enemy_strength', 200),
      (store_mul, ':var_0', '$g_enemy_strength', 3),
      (ge, '$g_ally_strength', ':var_0'),
    ], "We are ready to leave this area to you and jump on a bus if you promise that you'll let us leave without throwing stuff.", 'player_siege_ask_leave_unmolested', []],

  [anyone, 'player_siege_ask_surrender', [], 'Beat? Nah, mate. We can hold these streets 4 EVA!', 'close_window', []],

  [anyone|plyr, 'player_siege_ask_surrender_treatment', [], 'I give you nothing. Leave now or prepare to get yur arse kicked!', 'player_siege_ask_surrender_treatment_reject', []],

  [anyone, 'player_siege_ask_surrender_treatment_reject', [], 'Bastard.', 'close_window', []],

  [anyone|plyr, 'player_siege_ask_surrender_treatment', [], "Ah'll pay ye's all taxis so long as ye's fuck off. But I huv tae keep you as a hostage.", 'player_siege_ask_surrender_treatment_accept', []],

  [anyone, 'player_siege_ask_surrender_treatment_accept', [], 'Well, awright then. I give up.', 'close_window', [
      (assign, '$g_enemy_surrenders', 1),
    ]],

  [anyone|plyr, 'player_siege_ask_leave_unmolested', [], "Scout's honour, mate. You will not come under attack if you leave this area to us.", 'player_siege_ask_leave_unmolested_accept', []],

  [anyone, 'player_siege_ask_leave_unmolested_accept', [], "Very well. Then we leave this place to you. You have beat me. But we'll meet again.", 'close_window', [
      (assign, '$g_castle_left_to_player', 1),
    ]],

  [anyone|plyr, 'player_siege_ask_leave_unmolested', [], 'Nup. I want prisoners.', 'player_siege_ask_leave_unmolested_reject', []],

  [anyone, 'player_siege_ask_leave_unmolested_reject', [], 'We will defend these streets to the death. Get ready for a stramash.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 8),
      (troop_slot_eq, '$g_talk_troop', 2, 2),
    ], 'Thanks for letting me go, mate.', 'freed_lord_answer', [
      (call_script, 'script_remove_troop_from_prison', '$g_talk_troop'),
    ]],

  [anyone|plyr, 'freed_lord_answer', [
      (neg|ge, '$g_talk_troop_faction_relation', 0),
    ], "You're not going anywhere, 'friend'. You're my wife now.", 'freed_lord_answer_1', [
      (troop_set_slot, '$g_talk_troop', 8, 'p_main_party'),
      (party_force_add_prisoners, 'p_main_party', '$g_talk_troop', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -30),
      (call_script, 'script_change_player_relation_with_faction_ex', '$g_talk_troop_faction', -2),
      (call_script, 'script_event_hero_taken_prisoner_by_player', '$g_talk_troop'),
    ]],

  [anyone, 'freed_lord_answer_1', [], "I'll feed your baws to a granny pike for this, you bastard! Someday!", 'close_window', []],

  [anyone|plyr, 'freed_lord_answer', [], 'Right you. Ten second heid start.  Make a run for it.', 'freed_lord_answer_2', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 7),
      (call_script, 'script_change_player_honor', 2),
      (call_script, 'script_change_player_relation_with_faction_ex', '$g_talk_troop_faction', 2),
    ]],

  [anyone, 'freed_lord_answer_2', [], "Thanks, mate. I never forget someone who's done me a good turn.", 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 9),
      (troop_slot_eq, '$g_talk_troop', 2, 2),
    ], '{s43}', 'defeat_lord_answer', [
      (troop_set_slot, '$g_talk_troop', 10, -1),
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_surrender_offer_default'),
    ]],

  [anyone|plyr, 'defeat_lord_answer', [], 'You are my bitch now.', 'defeat_lord_answer_1', [
      (troop_set_slot, '$g_talk_troop', 8, 'p_main_party'),
      (party_force_add_prisoners, 'p_main_party', '$g_talk_troop', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -10),
      (call_script, 'script_change_player_relation_with_faction_ex', '$g_talk_troop_faction', -3),
      (call_script, 'script_event_hero_taken_prisoner_by_player', '$g_talk_troop'),
      (call_script, 'script_add_log_entry', 12, 'trp_player', -1, '$g_talk_troop', '$g_talk_troop_faction'),
    ]],

  [anyone, 'defeat_lord_answer_1', [], '...be gentle with me...', 'close_window', []],

  [anyone|plyr, 'defeat_lord_answer', [], "Good scrap, mate. You're free to go.", 'defeat_lord_answer_2', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 5),
      (call_script, 'script_change_player_honor', 3),
      (call_script, 'script_add_log_entry', 13, 'trp_player', -1, '$g_talk_troop', '$g_talk_troop_faction'),
    ]],

  [anyone, 'defeat_lord_answer_2', [], '{s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_prisoner_released_default'),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (neg|ge, '$g_encountered_party_relation', 0),
      (encountered_party_is_attacker),
      (eq, '$g_talk_troop_met', 1),
    ], '{playername}!', 'party_encounter_lord_hostile_attacker', []],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (neg|ge, '$g_encountered_party_relation', 0),
      (encountered_party_is_attacker),
    ], 'Oi!', 'party_encounter_lord_hostile_attacker', []],

  [anyone, 'party_encounter_lord_hostile_attacker', [
      (gt, '$g_comment_found', 0),
    ], '{s42}', 'party_encounter_lord_hostile_attacker', [
      (try_begin),
        (neg|eq, '$log_comment_relation_change', 0),
        (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', '$log_comment_relation_change'),
      (try_end),
      (assign, '$g_comment_found', 0),
    ]],

  [anyone, 'party_encounter_lord_hostile_attacker', [], '{s43}', 'party_encounter_lord_hostile_attacker_2', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_surrender_demand_default'),
    ]],

  [anyone|plyr, 'party_encounter_lord_hostile_attacker_2', [], "Look mate, I don't want to fight ye.", 'party_encounter_offer_dont_fight', []],

  [anyone|plyr, 'party_encounter_lord_hostile_attacker_2', [], "Dinnae hurt us! We're pathetic!", 'close_window', [
      (assign, '$g_player_surrenders', 1),
    ]],

  [anyone|plyr, 'party_encounter_lord_hostile_attacker_2', [], "You're fuckin' dead!", 'close_window', []],

  [anyone, 'party_encounter_offer_dont_fight', [
      (gt, '$g_talk_troop_relation', 30),
    ], "I owe you a favor, don't I. Well... all right then. I will let you go just this once.", 'close_window', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -7),
      (store_current_hours, ':var_0'),
      (val_add, ':var_0', 72),
      (party_set_slot, '$g_encountered_party', 3, ':var_0'),
      (party_ignore_player, '$g_encountered_party', 72),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'party_encounter_offer_dont_fight', [], "So? I want to fight you. And that's aw that matters.", 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (faction_slot_eq, '$g_talk_troop_faction', 21, 2),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
    ], '[Our first task is to seize a fortress. Then other lords will join us.]', 'pretender_start', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (eq, '$g_talk_troop', '$supported_pretender'),
    ], 'I await your counsel, {playername}.', 'supported_pretender_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (assign, '$pretender_told_story', 0),
      (eq, '$g_talk_troop_met', 0),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
    ], 'Do I know you?.', 'pretender_intro_1', []],

  [anyone|plyr, 'pretender_intro_1', [], 'My name is {playername}. At your sevice.', 'pretender_intro_2', []],

  [anyone|plyr, 'pretender_intro_1', [], 'I am {playername}. Perhaps you have heard of my exploits.', 'pretender_intro_2', []],

  [anyone, 'pretender_intro_2', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (val_sub, ':var_0', 'fac_kingdom_1'),
      (val_add, ':var_0', 'str_swadian_rebellion_pretender_intro'),
      (str_store_string, 48, ':var_0'),
    ], '{s48}', 'pretender_intro_3', []],

  [anyone|plyr, 'pretender_intro_3', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (str_store_faction_name, 12, ':var_0'),
      (faction_get_slot, ':var_1', ':var_0', 10),
      (str_store_troop_name, 11, ':var_1'),
    ], 'I thought {s12} was ruled by {s11}?', 'pretender_rebellion_cause_1', [
      (troop_set_slot, '$g_talk_troop', 140, 1),
    ]],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
    ], 'Greetings, {playername}', 'pretender_start', [
      (assign, '$pretender_told_story', 0),
    ]],

  [anyone|plyr, 'pretender_start', [
      (troop_slot_eq, '$g_talk_troop', 140, 1),
      (eq, '$pretender_told_story', 0),
    ], 'What was your story again, {reg65?my lady:sir}?', 'pretender_rebellion_cause_prelim', []],

  [anyone, 'pretender_rebellion_cause_prelim', [], 'I shall tell you.', 'pretender_rebellion_cause_1', []],

  [anyone, 'pretender_rebellion_cause_1', [], '{s48}', 'pretender_rebellion_cause_2', [
      (assign, '$pretender_told_story', 1),
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (val_sub, ':var_0', 'fac_kingdom_1'),
      (val_add, ':var_0', 'str_swadian_rebellion_pretender_story_1'),
      (str_store_string, 48, ':var_0'),
    ]],

  [anyone, 'pretender_rebellion_cause_2', [], '{s48}', 'pretender_rebellion_cause_3', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (val_sub, ':var_0', 'fac_kingdom_1'),
      (val_add, ':var_0', 'str_swadian_rebellion_pretender_story_2'),
      (str_store_string, 48, ':var_0'),
    ]],

  [anyone, 'pretender_rebellion_cause_3', [], '{s48}', 'pretender_start', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (val_sub, ':var_0', 'fac_kingdom_1'),
      (val_add, ':var_0', 'str_swadian_rebellion_pretender_story_3'),
      (str_store_string, 48, ':var_0'),
    ]],

  [anyone|plyr, 'pretender_start', [
      (troop_slot_eq, '$g_talk_troop', 140, 1),
    ], 'I want to take up your cause and help you reclaim your throne!', 'pretender_discuss_rebellion_1', []],

  [anyone|plyr, 'pretender_start', [], 'I must leave now.', 'pretender_end', []],

  [anyone, 'pretender_discuss_rebellion_1', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (faction_get_slot, ':var_1', ':var_0', 10),
      (str_store_troop_name, 11, ':var_1'),
    ], 'Are you sure you will be up to the task, {playername}? Reclaiming my throne will be no simple matter. The lords of our realm have all sworn oaths of homage to {s11}. Such oaths to a usurper are of course invalid, and we can expect some of the lords to side with us, but it will be a very tough and challenging struggle ahead.', 'pretender_discuss_rebellion_2', []],

  [anyone|plyr, 'pretender_discuss_rebellion_2', [], 'I am ready for this struggle.', 'pretender_discuss_rebellion_3', []],

  [anyone|plyr, 'pretender_discuss_rebellion_2', [], 'You are right. Perhaps, I should think about this some more.', 'pretender_end', []],

  [anyone, 'pretender_discuss_rebellion_3', [
      (neg|troop_slot_ge, 'trp_player', 7, 200),
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (faction_get_slot, ':var_1', ':var_0', 10),
      (str_store_troop_name, 11, ':var_1'),
    ], "I have no doubt that your support for my cause is heartfelt, {playername}, and I am grateful to you for it. But I don't think we have much of a chance of success. If you can gain renown in the battlefield and make a name for yourself as a great commander, then our friends would not hesitate to join our cause, and our enemies would be wary to take up arms against us. When that time comes, I will come with you gladly. But until that time, it will be wiser not to openly challange the usurper, {s11}.", 'close_window', []],

  [anyone, 'pretender_discuss_rebellion_3', [
      (gt, '$supported_pretender', 0),
      (str_store_troop_name, 17, '$supported_pretender'),
    ], "Haven't you already taken up the cause of {s17}? You must have a very strong sense of justice, indeed. But no, thanks. I will not be part of your game.", 'close_window', []],

  [anyone, 'pretender_discuss_rebellion_3', [
      (gt, '$players_kingdom', 0),
      (neg|eq, '$players_kingdom', 'fac_player_supporters_faction'),
      (neg|eq, '$players_kingdom', 'fac_player_faction'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (neg|eq, '$players_kingdom', ':var_0'),
      (gt, '$player_has_homage', 0),
      (str_store_faction_name, 16, '$players_kingdom'),
      (faction_get_slot, ':var_1', '$players_kingdom', 10),
      (str_store_troop_name, 15, ':var_1'),
      (str_store_faction_name, 17, ':var_0'),
    ], '{playername}, you are already oath-bound to serve {s15}. As such, I cannot allow you to take up my cause, and let my enemies claim that I am but a mere puppet of {s16}. No, if I am to have the throne of {s17}, I must do it due to the righteousness of my cause and the support of my subjects alone. If you want to help me, you must first free yourself of your oath to {s15}.', 'close_window', []],

  [anyone, 'pretender_discuss_rebellion_3', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (str_store_faction_name, 12, ':var_0'),
      (faction_get_slot, ':var_1', ':var_0', 10),
      (str_store_troop_name, 11, ':var_1'),
    ], 'You are a capable warrior, {playername}, and I am sure with your renown as a commander, and my righteous cause, the nobles and the good people of {s12} will flock to our support. The time is ripe for us to act! I will come with you, and together, we will topple the usurper {s11} and take the throne from his bloodied hands. But first, you must give me your oath of homage and accept me as your liege {reg65?lady:lord}.', 'pretender_rebellion_ready', []],

  [anyone, 'pretender_discuss_rebellion', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (assign, '$town_to_rebel', 0),
      (assign, '$town_to_approach', 0),
      (troop_get_slot, ':var_0', '$g_talk_troop', 14),
      (try_for_range, ':var_1', 'p_town_1', 'p_castle_1'),
        (store_faction_of_party, ':var_2', ':var_1'),
        (eq, ':var_2', ':var_0'),
        (party_get_slot, ':var_3', ':var_1', 35),
        (neg|eq, ':var_3', 5),
        (try_begin),
          (party_slot_ge, ':var_1', 77, 30),
          (assign, '$town_to_rebel', ':var_1'),
        (else_try),
          (assign, '$town_to_approach', ':var_1'),
          (assign, ':var_4', 1),
          (try_begin),
          (try_end),
        (try_end),
      (try_end),
      (eq, '$town_to_rebel', 0),
      (gt, '$town_to_approach', 0),
      (gt, ':var_4', 0),
    ], '[Before we rebel, I want you to raise support for my cause. I have always had strong backing from the town of {s4}, but you may have good ties in other places. Are you up for that?]', 'pretender_town_quest', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 141),
      (str_store_party_name, 4, ':var_0'),
    ]],

  [anyone, 'pretender_discuss_rebellion', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (eq, '$town_to_rebel', 0),
      (gt, '$town_to_approach', 0),
    ], '[Before we rebel, I want you to raise support for my cause. If you have good ties with any towns, you should try there. Are you up for that?]', 'pretender_town_quest', []],

  [anyone, 'pretender_discuss_rebellion', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (eq, '$town_to_approach', 0),
    ], "[Circumstances aren't really right for a rebellion right now. Let us lay low for a while]", 'pretender_start', []],

  [anyone, 'pretender_discuss_rebellion', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (gt, '$town_to_rebel', 0),
      (gt, '$players_kingdom', 0),
    ], '[You have laid the groundwork for a rebellion, but you are affiliated with another liege]', 'pretender_start', []],

  [anyone, 'pretender_discuss_rebellion', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (gt, '$town_to_rebel', 0),
    ], 'You have done good work. {s4} and possibly other towns are ready to rebel. Whenever you are ready, let us ride forth to war.', 'pretender_rebellion_ready', [
      (str_store_party_name, 4, '$town_to_rebel'),
    ]],

  [anyone|plyr, 'pretender_rebellion_ready', [
      (troop_get_type, reg3, '$g_talk_troop'),
    ], 'I am ready to pledge myself to your cause, {reg3?my lady:sir}.', 'lord_give_oath_2', []],

  [anyone|plyr, 'pretender_rebellion_ready', [], 'Let us bide our time a little longer.', 'pretender_end', []],

  [anyone, 'lord_give_conclude_2', [
      (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
    ], 'Forward, then! Our first task is to take hold of a fortress and persuade other lords to join us. You lead the way!', 'close_window', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 25),
      (faction_set_slot, '$g_talk_troop_faction', 21, 0),
      (party_force_add_members, 'p_main_party', '$supported_pretender', 1),
      (troop_set_slot, '$supported_pretender', 12, 0),
      (troop_set_auto_equip, '$supported_pretender', 0),
      (str_store_troop_name_link, 6, '$supported_pretender'),
      (display_message, '@{s6} has joined your party.'),
      (assign, '$player_made_legitimacy_claim', 0),
      (assign, '$player_made_benefit_claim', 0),
      (assign, '$player_made_strength_claim', 0),
      (assign, '$player_made_benefit_claim', 0),
      (store_relation, ':var_0', '$supported_pretender_old_faction', 'fac_player_supporters_faction'),
      (val_min, ':var_0', -50),
      (call_script, 'script_set_player_relation_with_faction', '$supported_pretender_old_faction', ':var_0'),
      (str_store_faction_name, 1, '$supported_pretender_old_faction'),
      (faction_set_name, 'fac_player_supporters_faction', '@{s1} Rebels'),
      (faction_set_color, 'fac_player_supporters_faction', 16711680),
      (call_script, 'script_update_all_notes'),
    ]],

  [anyone|plyr, 'pretender_town_quest', [], '[Abracadabra - the town is ready]', 'pretender_discuss_rebellion', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 141),
      (party_set_slot, ':var_0', 77, 40),
    ]],

  [anyone|plyr, 'pretender_town_quest', [], '[Not interested, thanks]', 'pretender_end', []],

  [anyone, 'pretender_end', [], 'Farewell for now, then.', 'close_window', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (neg|eq, '$g_talk_troop_met', 0),
      (gt, '$g_time_since_last_talk', 24),
      (gt, '$g_talk_troop_relation', -10),
      (store_random_in_range, ':var_0', 0, 100),
      (neg|ge, ':var_0', 30),
      (eq, '$talk_context', 0),
      (call_script, 'script_cf_troop_get_random_enemy_troop_with_occupation', '$g_talk_troop', 2),
      (assign, ':var_1', reg0),
      (troop_get_slot, ':var_2', ':var_1', 22),
      (ge, ':var_2', 20),
      (str_store_troop_name, 6, ':var_1'),
      (assign, '$temp', ':var_1'),
    ], "I heard that you have befriended that {s43} called {s6}. Believe me, you can't trust that man. You should end your dealings with him.", 'lord_event_choose_friend', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_lord_insult_default'),
    ]],

  [anyone|plyr, 'lord_event_choose_friend', [], 'I assure you, {s65}, I am no friend of {s6}.', 'lord_event_choose_friend_renounce', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 5),
      (call_script, 'script_change_player_relation_with_troop', '$temp', -10),
    ]],

  [anyone, 'lord_event_choose_friend_renounce', [], "Glad news, {playername}. I would fear for your safety otherwise. If you do encounter {s6}, be on your guard and don't believe a word.", 'lord_pretalk', []],

  [anyone|plyr, 'lord_event_choose_friend', [], "{s6} is an honourable man, you've no right to speak of him thus.", 'lord_event_choose_friend_defend', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -10),
      (call_script, 'script_change_player_relation_with_troop', '$temp', 5),
    ]],

  [anyone, 'lord_event_choose_friend_defend', [], "As you like, {playername}. A fool you might be, but a loyal fool at the least. {s6}'s loyalty may not be so steadfast, however...", 'lord_pretalk', []],

  [anyone|plyr, 'lord_event_choose_friend', [], "I don't want to be involved in your quarrel with {s6}.", 'lord_event_choose_friend_neutral', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -2),
      (call_script, 'script_change_player_relation_with_troop', '$temp', -3),
    ]],

  [anyone, 'lord_event_choose_friend_neutral', [], "Hmph. As you wish, {playername}. Just remember that a {man/woman} needs friends in this world, and you'll never make any if you never stand with anyone.", 'lord_pretalk', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (check_quest_active, 'qst_join_faction'),
      (eq, '$g_invite_faction_lord', '$g_talk_troop'),
      (try_begin),
        (gt, '$g_invite_offered_center', 0),
        (store_faction_of_party, ':var_0', '$g_invite_offered_center'),
        (neg|eq, ':var_0', '$g_talk_troop_faction'),
        (call_script, 'script_get_poorest_village_of_faction', '$g_talk_troop_faction'),
        (assign, '$g_invite_offered_center', reg0),
      (try_end),
    ], "{playername}, I've been looking out for ye. Word has reached my ears of your madness. I keep hearing such tales of drunkenness and cruelty that my mind was quickly made up. I knew that I had found someone worthy of becoming my pal.", 'lord_invite_1', []],

  [anyone|plyr, 'lord_invite_1', [], 'Ta much, {s65}.', 'lord_invite_2', []],

  [anyone|plyr, 'lord_invite_1', [], "It's aboot time some cunt noticed.", 'lord_invite_2', []],

  [anyone, 'lord_invite_2', [], 'So, {playername}; are you ready to sign up with us?', 'lord_invite_3', []],

  [anyone|plyr, 'lord_invite_3', [], 'Aye, {s65}.', 'lord_give_oath_2', []],

  [anyone|plyr, 'lord_invite_3', [], "Nup. I cannae be arsed takin' orders.", 'lord_enter_service_reject', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (neg|eq, '$g_talk_troop_met', 0),
      (gt, '$g_time_since_last_talk', 24),
      (gt, '$g_talk_troop_relation', 50),
      (gt, '$g_talk_troop_faction_relation', 10),
      (neg|gt, '$talk_context', 4),
    ], "If it isn't my pal, {playername}...", 'lord_start', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (neg|eq, '$g_talk_troop_met', 0),
      (gt, '$g_time_since_last_talk', 24),
      (gt, '$g_talk_troop_relation', 10),
      (neg|gt, '$talk_context', 4),
    ], 'Awright {playername}...?', 'lord_start', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (neg|eq, '$g_talk_troop_met', 0),
      (gt, '$g_time_since_last_talk', 24),
      (neg|gt, '$talk_context', 4),
    ], 'Hello again, {playername}...', 'lord_start', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (eq, '$g_talk_troop_met', 0),
      (ge, '$g_talk_troop_faction_relation', 0),
      (neg|gt, '$talk_context', 4),
    ], 'Who the fuck are you supposed to be?', 'lord_meet_neutral', []],

  [anyone|plyr, 'lord_meet_neutral', [], "I am {playername}. And you're a cheeky cunt.", 'lord_intro', []],

  [anyone|plyr, 'lord_meet_neutral', [], "My name's {playername}. How can I help ye's?", 'lord_intro', []],

  [anyone, 'lord_intro', [], '{s11}', 'lord_start', [
      (faction_get_slot, ':var_0', '$g_talk_troop_faction', 10),
      (str_store_faction_name, 6, '$g_talk_troop_faction'),
      (assign, reg4, 0),
      (str_store_troop_name, 4, '$g_talk_troop'),
      (try_begin),
        (eq, ':var_0', '$g_talk_troop'),
        (str_store_string, 9, '@I am {s4}, the Boss of {s6}', 0),
      (else_try),
        (str_store_string, 9, '@I am {s4}, a member of {s6}', 0),
      (try_end),
      (assign, ':var_1', 0),
      (str_clear, 8),
      (try_for_range_backwards, ':var_2', 'p_town_1', 'p_salt_mine'),
        (party_slot_eq, ':var_2', 7, '$g_talk_troop'),
        (try_begin),
          (eq, ':var_1', 0),
          (str_store_party_name, 8, ':var_2'),
        (else_try),
          (eq, ':var_1', 1),
          (str_store_party_name, 7, ':var_2'),
          (str_store_string, 8, '@{s7} and {s8}'),
        (else_try),
          (str_store_party_name, 7, ':var_2'),
          (str_store_string, 8, '@{s7}, {s8}'),
        (try_end),
        (val_add, ':var_1', 1),
      (try_end),
      (assign, reg5, ':var_1'),
      (str_store_string, 11, '@{s9}{reg5? and the lord of {s8}.:.', 0),
    ]],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (eq, '$g_talk_troop_met', 0),
      (neg|ge, '$g_talk_troop_faction_relation', 0),
      (neg|gt, '$talk_context', 4),
    ], '{s43}', 'lord_meet_enemy', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_enemy_meet_default'),
    ]],

  [anyone|plyr, 'lord_meet_enemy', [], 'I am {playername}, {s65}.', 'lord_intro', []],

  [anyone|plyr, 'lord_meet_enemy', [], 'They know me as {playername}. Mark it down, you shall be hearing of me a lot.', 'lord_intro', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 2),
      (neg|gt, '$talk_context', 4),
    ], 'Well, {playername}...', 'lord_start', []],

  [anyone, 'lord_start', [
      (gt, '$g_comment_found', 0),
    ], '{s42}', 'lord_start', [
      (try_begin),
        (neg|eq, '$log_comment_relation_change', 0),
        (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', '$log_comment_relation_change'),
      (try_end),
      (assign, '$g_comment_found', 0),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_lend_surgeon'),
      (quest_slot_eq, 'qst_lend_surgeon', 6, '$g_talk_troop'),
    ], "Your surgeon managed to convince my friend and made the operation.  The matter is in God's hands now,, and all we can do is pray for his recovery. Anyway, I thank you for lending your surgeon to me {sir/madam}. You have a noble spirit. I will not forget it.", 'lord_generic_mission_completed', [
      (call_script, 'script_finish_quest', 'qst_lend_surgeon', 100),
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_incriminate_loyal_commander'),
      (check_quest_succeeded, 'qst_incriminate_loyal_commander'),
      (quest_get_slot, ':var_1', 'qst_incriminate_loyal_commander', 2),
      (str_store_troop_name, 3, ':var_1'),
      (quest_get_slot, reg5, 'qst_incriminate_loyal_commander', 22),
    ], "Hah! Our little plot against {s3} worked perfectly, {playername}. The fool has lost one of his most valuable retainers, and we are one step closer to bringing him to his knees. Here, this purse contains {reg5} yen, and I wish you to have it. You deserve every copper. And, need I remind you, there could be much more to come if you've a mind to earn it...", 'lord_generic_mission_completed', [
      (call_script, 'script_end_quest', 'qst_incriminate_loyal_commander'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 5),
      (call_script, 'script_change_player_honor', -10),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_incriminate_loyal_commander'),
      (check_quest_failed, 'qst_incriminate_loyal_commander'),
    ], "You werent't able to complete a simple task. I had set up everything. The only thing you needed to do was sacrifice a messenger, and we would be celebrating now. But no, you were too damned honorable, weren't you?", 'close_window', [
      (call_script, 'script_end_quest', 'qst_incriminate_loyal_commander'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -5),
      (call_script, 'script_change_player_honor', 3),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_meet_spy_in_enemy_town'),
      (check_quest_succeeded, 'qst_meet_spy_in_enemy_town'),
    ], 'Have you brought me any news about that task I gave you? You know the one I mean...', 'quest_meet_spy_in_enemy_town_completed', []],

  [anyone|plyr, 'quest_meet_spy_in_enemy_town_completed', [], 'I have the reports you wanted right here.', 'quest_meet_spy_in_enemy_town_completed_2', []],

  [anyone, 'quest_meet_spy_in_enemy_town_completed_2', [], "Ahh, well done. It's good to have competent {men/people} on my side. Here is the payment I promised you.", 'lord_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
      (add_xp_as_reward, 500),
      (quest_get_slot, ':var_0', 'qst_meet_spy_in_enemy_town', 22),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_0'),
      (call_script, 'script_end_quest', 'qst_meet_spy_in_enemy_town'),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_raid_caravan_to_start_war'),
      (check_quest_succeeded, 'qst_raid_caravan_to_start_war'),
      (quest_get_slot, ':var_1', 'qst_raid_caravan_to_start_war', 3),
      (str_store_faction_name, 13, ':var_1'),
    ], "Brilliant work, {playername}! Your caravan raids really got their attention, I must say. I've just received word that {s13} has declared war! Now the time has come for us to reap the benefits of our hard work, {playername}. And by that I of course mean taking and plundering {s13} land! This war is going to make us rich {men/souls}, mark my words!", 'lord_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 10),
      (try_for_range, ':var_0', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (store_troop_faction, ':var_1', ':var_0'),
        (eq, ':var_1', '$players_kingdom'),
        (neg|eq, ':var_0', '$g_talk_troop'),
        (store_random_in_range, ':var_2', -5, 4),
        (call_script, 'script_change_player_relation_with_troop', ':var_0', ':var_2'),
      (try_end),
      (call_script, 'script_troop_add_gold', 'trp_player', 500),
      (add_xp_as_reward, 2000),
      (call_script, 'script_change_player_honor', -5),
      (call_script, 'script_end_quest', 'qst_raid_caravan_to_start_war'),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_raid_caravan_to_start_war'),
      (check_quest_failed, 'qst_raid_caravan_to_start_war'),
    ], "You incompetent buffoon! What in Hell made you think that getting yourself captured while trying to start a war was a good idea? These plans took months to prepare, and now everything's been ruined! I will not forget this, {playername}. Oh, be assured that I will not.", 'lord_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -10),
      (call_script, 'script_end_quest', 'qst_raid_caravan_to_start_war'),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_collect_debt'),
      (quest_slot_eq, 'qst_collect_debt', 11, 1),
      (quest_get_slot, ':var_1', 'qst_collect_debt', 2),
      (str_store_troop_name, 7, ':var_1'),
      (quest_get_slot, ':var_2', 'qst_collect_debt', 10),
      (store_div, reg3, ':var_2', 5),
      (store_sub, reg4, ':var_2', reg3),
    ], "I'm told that you've collected the money owed me from {s7}. Good, it's past time I had it back. I believe I promised to give you one-fifth of it all, eh? Well, that makes {reg3} yen, so if you give me my share -- that's {reg4} yen -- you can keep the rest.", 'lord_collect_debt_completed', []],

  [anyone|plyr, 'lord_collect_debt_completed', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', reg4),
    ], 'Of course, {s65}. {reg4} yen, all here.', 'lord_collect_debt_pay', []],

  [anyone, 'lord_collect_debt_pay', [], "I must admit I'm impressed, {playername}. I had lost hope of ever getting this money back. Please accept my sincere thanks.", 'lord_pretalk', [
      (troop_remove_gold, 'trp_player', reg4),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
      (add_xp_as_reward, 100),
      (call_script, 'script_end_quest', 'qst_collect_debt'),
    ]],

  [anyone|plyr, 'lord_collect_debt_completed', [], "I am afraid I don't have the money with me sir.", 'lord_collect_debt_no_pay', []],

  [anyone, 'lord_collect_debt_no_pay', [], "Is this a joke? I know full well that {s7} gave you the money, and I want every yen owed to me, {sir/madam}. As far as I'm concerned, I hold you personally in my debt until I see that silver.", 'close_window', [
      (call_script, 'script_change_debt_to_troop', '$g_talk_troop', reg4),
      (call_script, 'script_end_quest', 'qst_collect_debt'),
      (call_script, 'script_objectionable_action', 4, 'str_squander_money'),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_kill_local_merchant'),
      (check_quest_succeeded, 'qst_kill_local_merchant'),
      (quest_slot_eq, 'qst_kill_local_merchant', 11, 1),
    ], "I heard you got rid of that poxy merchant that was causing me so much grief. I can see you're not afraid to get your hands dirty, eh? I like that in a {man/woman}. Here's your reward. Remember, {playername}, stick with me and we'll go a long, long way together.", 'close_window', [
      (call_script, 'script_troop_add_gold', 'trp_player', 600),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 4),
      (add_xp_as_reward, 300),
      (call_script, 'script_end_quest', 'qst_kill_local_merchant'),
      (call_script, 'script_objectionable_action', 3, 'str_murder_merchant'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_kill_local_merchant'),
      (check_quest_failed, 'qst_kill_local_merchant'),
    ], "Oh, it's you. Enlighten me, how exactly does one lose a simple fight to some poxy, lowborn merchant? Truly, if I ever need my guardsmen to take a lesson in how to lay down and die, I'll be sure to come to you. Just leave me be, {playername}, I have things to do.", 'close_window', [
      (call_script, 'script_end_quest', 'qst_kill_local_merchant'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_kill_local_merchant'),
      (check_quest_succeeded, 'qst_kill_local_merchant'),
      (quest_slot_eq, 'qst_kill_local_merchant', 11, 2),
    ], 'You! Do you have sawdust between your ears? Did you think that when I said to kill the merchant, I meant you to have a nice chat with him and then let him go?! What possessed you?', 'lord_kill_local_merchant_let_go', []],

  [anyone|plyr, 'lord_kill_local_merchant_let_go', [], 'Sir, I made sure he will not act against you.', 'lord_kill_local_merchant_let_go_2', []],

  [anyone, 'lord_kill_local_merchant_let_go_2', [], "Piffle. You were supposed to remove him, not give him a sermon and send him on his way. He had better do as you say, or you'll both regret it. Here, this is half the money I promised you. Don't say a word, {playername}, you're lucky to get even that. I have little use for {men/people} who cannot follow orders.", 'lord_pretalk', [
      (call_script, 'script_troop_add_gold', 'trp_player', 300),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (add_xp_as_reward, 500),
      (call_script, 'script_end_quest', 'qst_kill_local_merchant'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_start', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_follow_spy'),
      (eq, '$qst_follow_spy_no_active_parties', 1),
      (party_count_prisoners_of_type, ':var_1', 'p_main_party', 'trp_spy'),
      (party_count_prisoners_of_type, ':var_2', 'p_main_party', 'trp_spy_partner'),
      (gt, ':var_1', 0),
      (gt, ':var_2', 0),
    ], "Beautiful work, {playername}! You captured both the spy and his handler, just as I'd hoped, and the pair are now safely ensconced in my dungeon, waiting to be questioned. My torturer shall be busy tonight! Anyway, I'm very pleased with your success, {playername}, and I give you this purse as a token of my appreciation.", 'lord_follow_spy_completed', [
      (party_remove_prisoners, 'p_main_party', 'trp_spy', 1),
      (party_remove_prisoners, 'p_main_party', 'trp_spy_partner', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 4),
      (call_script, 'script_troop_add_gold', 'trp_player', 2000),
      (add_xp_as_reward, 4000),
      (call_script, 'script_end_quest', 'qst_follow_spy'),
    ]],

  [anyone, 'lord_start', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_follow_spy'),
      (eq, '$qst_follow_spy_no_active_parties', 1),
      (party_count_prisoners_of_type, ':var_1', 'p_main_party', 'trp_spy'),
      (party_count_prisoners_of_type, ':var_2', 'p_main_party', 'trp_spy_partner'),
      (gt, ':var_1', 0),
      (eq, ':var_2', 0),
    ], "Blast and damn you! I wanted TWO prisoners, {playername} -- what you've brought me is one step short of useless! I already know everything the spy knows, it was the handler I was after. Here, half a job gets you half a reward. Take it and begone.", 'lord_follow_spy_half_completed', [
      (party_remove_prisoners, 'p_main_party', 'trp_spy', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
      (call_script, 'script_troop_add_gold', 'trp_player', 1000),
      (add_xp_as_reward, 400),
      (call_script, 'script_end_quest', 'qst_follow_spy'),
    ]],

  [anyone, 'lord_start', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_follow_spy'),
      (eq, '$qst_follow_spy_no_active_parties', 1),
      (party_count_prisoners_of_type, ':var_1', 'p_main_party', 'trp_spy'),
      (party_count_prisoners_of_type, ':var_2', 'p_main_party', 'trp_spy_partner'),
      (eq, ':var_1', 0),
      (gt, ':var_2', 0),
    ], "I asked you for two prisoners, {playername}, not one. Two. Still, I suppose you did capture the spy's handler, the more important one of the pair. The spy will not dare return here and will prove quite useless to whatever master he served. 'Tis better than nothing. However, you'll understand if I pay you half the promised reward for what is but half a success.", 'lord_follow_spy_half_completed', [
      (party_remove_prisoners, 'p_main_party', 'trp_spy_partner', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (call_script, 'script_troop_add_gold', 'trp_player', 1000),
      (add_xp_as_reward, 400),
      (call_script, 'script_end_quest', 'qst_follow_spy'),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_follow_spy'),
      (eq, '$qst_follow_spy_no_active_parties', 1),
      (party_count_prisoners_of_type, ':var_1', 'p_main_party', 'trp_spy'),
      (party_count_prisoners_of_type, ':var_2', 'p_main_party', 'trp_spy_partner'),
      (eq, ':var_1', 0),
      (eq, ':var_2', 0),
    ], "Truly, {playername}, you are nothing short of totally incompetent. Failing to capture both the spy AND his handler plumbs astonishing new depths of failure. Forget any reward I offered you. You've done nothing to earn it.", 'lord_follow_spy_failed', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -2),
      (call_script, 'script_end_quest', 'qst_follow_spy'),
    ]],

  [anyone|plyr, 'lord_follow_spy_half_completed', [], 'I did my best, {s65}.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_follow_spy_completed', [], 'Thank you, {s65}.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_follow_spy_failed', [], 'Hrm. As you like, {s65}.', 'lord_pretalk', []],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_bring_back_runaway_serfs'),
      (check_quest_succeeded, 'qst_bring_back_runaway_serfs'),
    ], "Damn me, but you've done it, {playername}. All the serfs are back and they're busy preparing for the harvest. You certainly earned your reward. Here, take it, with my compliments.", 'lord_generic_mission_completed', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 4),
      (call_script, 'script_troop_add_gold', 'trp_player', 300),
      (add_xp_as_reward, 300),
      (call_script, 'script_end_quest', 'qst_bring_back_runaway_serfs'),
      (call_script, 'script_objectionable_action', 3, 'str_round_up_serfs'),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_bring_back_runaway_serfs'),
      (check_quest_failed, 'qst_bring_back_runaway_serfs'),
    ], '{playername}. I have been waiting patiently for my serfs, yet none have returned. Have you an explanation? Were you outwitted by simple fieldhands, or are you merely incompetent? Or perhaps you are plotting with my enemies, intending to ruin me...', 'lord_bring_back_runaway_serfs_failed', []],

  [anyone|plyr, 'lord_bring_back_runaway_serfs_failed', [], 'Forgive me, {s65}, those serfs were slippery as eels.', 'lord_bring_back_runaway_serfs_failed_1a', []],

  [anyone|plyr, 'lord_bring_back_runaway_serfs_failed', [], 'Perhaps if you had treated them better...', 'lord_bring_back_runaway_serfs_failed_1b', []],

  [anyone, 'lord_bring_back_runaway_serfs_failed_1a', [], 'Hmph, that is hardly an excuse for failure, {playername}. Now if you will excuse me, I need to recruit new men to work these fields before we all starve.', 'lord_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
      (call_script, 'script_end_quest', 'qst_bring_back_runaway_serfs'),
    ]],

  [anyone, 'lord_bring_back_runaway_serfs_failed_1b', [], 'Hah, now you reveal your true colours, traitor! Your words match your actions all too well. I should never have trusted you.', 'close_window', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -10),
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (call_script, 'script_change_player_relation_with_center', ':var_0', 6),
      (call_script, 'script_end_quest', 'qst_bring_back_runaway_serfs'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_bring_back_runaway_serfs'),
      (check_quest_concluded, 'qst_bring_back_runaway_serfs'),
      (assign, reg17, '$qst_bring_back_runaway_serfs_num_parties_returned'),
    ], "You disappoint me, {playername}. There were 3 groups of serfs that I charged you to return. 3. Not {reg17}. I suppose the ones who did come back shall have to work twice as hard to make up for those that got away. As for your reward, {playername}, I'll only pay you for the serfs you returned, not the ones you let fly. Here. Take it, and let this business be done.", 'lord_runaway_serf_half_completed', [
      (store_mul, ':var_0', '$qst_bring_back_runaway_serfs_num_parties_returned', 100),
      (val_div, ':var_0', 2),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', '$qst_bring_back_runaway_serfs_num_parties_returned'),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_0'),
      (add_xp_as_reward, ':var_0'),
      (call_script, 'script_objectionable_action', 3, 'str_round_up_serfs'),
      (call_script, 'script_end_quest', 'qst_bring_back_runaway_serfs'),
    ]],

  [anyone|plyr, 'lord_runaway_serf_half_completed', [], 'Thank you, {s65}. You are indeed generous.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_runaway_serf_half_completed', [], 'Bah, this proved to be a waste of my time.', 'lord_pretalk', []],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_deal_with_bandits_at_lords_village'),
      (check_quest_succeeded, 'qst_deal_with_bandits_at_lords_village'),
    ], '{playername}, I was told that you have crushed the bandits at my village of {s5}. Please know that I am most grateful to you for that. Please, let me pay the expenses of your campaign. Here, I hope these {reg14} yen will be adequate.', 'lord_deal_with_bandits_completed', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
      (store_character_level, ':var_0', 'trp_player'),
      (store_mul, ':var_1', ':var_0', 20),
      (val_add, ':var_1', 300),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_1'),
      (add_xp_as_reward, 350),
      (call_script, 'script_end_quest', 'qst_deal_with_bandits_at_lords_village'),
      (assign, reg14, ':var_1'),
      (quest_get_slot, ':var_2', 'qst_deal_with_bandits_at_lords_village', 1),
      (str_store_party_name, 5, ':var_2'),
    ]],

  [anyone|plyr, 'lord_deal_with_bandits_completed', [], 'Not a problem, {s65}.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_deal_with_bandits_completed', [], 'Glad to be of service.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_deal_with_bandits_completed', [], "It was mere child's play.", 'lord_pretalk', []],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_deal_with_bandits_at_lords_village'),
      (check_quest_concluded, 'qst_deal_with_bandits_at_lords_village'),
    ], 'Damn it, {playername}. I heard that you were unable to drive off the bandits from my village of {s5}, and thanks to you, my village now lies in ruins. Everyone said that you were a capable warrior, but appearently, they were wrong.', 'lord_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -5),
      (call_script, 'script_end_quest', 'qst_deal_with_bandits_at_lords_village'),
      (quest_get_slot, ':var_0', 'qst_deal_with_bandits_at_lords_village', 1),
      (str_store_party_name, 5, ':var_0'),
    ]],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_deliver_cattle_to_army'),
      (check_quest_succeeded, 'qst_deliver_cattle_to_army'),
      (quest_get_slot, reg13, 'qst_deliver_cattle_to_army', 10),
    ], "Ah, {playername}. My quartermaster has informed me of your delivery, {reg13} heads of cattle, as I requested. I'm impressed.", 'lord_deliver_cattle_to_army_thank', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (quest_get_slot, ':var_0', 'qst_deliver_cattle_to_army', 10),
      (store_mul, ':var_1', ':var_0', 100),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_1'),
      (val_div, ':var_1', 5),
      (add_xp_as_reward, ':var_1'),
      (call_script, 'script_end_quest', 'qst_deliver_cattle_to_army'),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (setup_quest_text, 'qst_follow_army'),
      (str_store_string, 2, '@Your mission is complete, {s9} wants you to resume following his army until further notice.'),
      (call_script, 'script_start_quest', 'qst_follow_army', '$g_talk_troop'),
      (assign, '$g_player_follow_army_warnings', 0),
    ]],

  [anyone|plyr, 'lord_deliver_cattle_to_army_thank', [], 'Not a problem, {s65}.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_deliver_cattle_to_army_thank', [], 'Glad to be of service.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_deliver_cattle_to_army_thank', [], "Mere child's play.", 'lord_pretalk', []],

  [anyone, 'lord_start', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_scout_waypoints'),
      (check_quest_succeeded, 'qst_scout_waypoints'),
      (str_store_party_name, 13, '$qst_scout_waypoints_wp_1'),
      (str_store_party_name, 14, '$qst_scout_waypoints_wp_2'),
      (str_store_party_name, 15, '$qst_scout_waypoints_wp_3'),
    ], 'You make a good scout, {playername}. My runner just brought me your reports of the mission to {s13}, {s14} and {s15}. Well done.', 'lord_scout_waypoints_thank', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (add_xp_as_reward, 100),
      (call_script, 'script_end_quest', 'qst_scout_waypoints'),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (setup_quest_text, 'qst_follow_army'),
      (str_store_string, 2, '@Your mission is complete, {s9} wants you to resume following his army until further notice.'),
      (call_script, 'script_start_quest', 'qst_follow_army', '$g_talk_troop'),
      (assign, '$g_player_follow_army_warnings', 0),
    ]],

  [anyone|plyr, 'lord_scout_waypoints_thank', [], 'A simple task, {s65}.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_scout_waypoints_thank', [], "Nothing I couldn't handle.", 'lord_pretalk', []],

  [anyone|plyr, 'lord_scout_waypoints_thank', [], 'My pleasure, sir.', 'lord_pretalk', []],

  [anyone, 'lord_start', [
      (check_quest_active, 'qst_follow_army'),
      (faction_slot_eq, '$g_talk_troop_faction', 7, '$g_talk_troop'),
      (eq, '$g_random_army_quest', 'qst_deliver_cattle_to_army'),
      (quest_get_slot, ':var_0', '$g_random_army_quest', 10),
      (assign, reg3, ':var_0'),
    ], "The army's supplies are dwindling too quickly, {playername}. I need you to bring me {reg3} heads of cattle so I can keep the troops fed. I care very little about where you get them, just bring them to me as soon as you can.", 'lord_mission_told_deliver_cattle_to_army', []],

  [anyone|plyr, 'lord_mission_told_deliver_cattle_to_army', [], 'Very well, I can find you some cattle.', 'lord_mission_told_deliver_cattle_to_army_accepted', []],

  [anyone|plyr, 'lord_mission_told_deliver_cattle_to_army', [], 'Sorry, sir, I have other plans.', 'lord_mission_told_deliver_cattle_to_army_rejected', []],

  [anyone, 'lord_mission_told_deliver_cattle_to_army_accepted', [], 'Excellent! You know what to do, {playername}, now get to it. I need that cattle sooner rather than later.', 'close_window', [
      (call_script, 'script_end_quest', 'qst_follow_army'),
      (quest_get_slot, ':var_0', '$g_random_army_quest', 10),
      (str_store_troop_name_link, 13, '$g_talk_troop'),
      (assign, reg3, ':var_0'),
      (setup_quest_text, '$g_random_army_quest'),
      (str_store_string, 2, '@{s13} asked you to gather {reg3} heads of cattle and deliver them back to him.'),
      (call_script, 'script_start_quest', '$g_random_army_quest', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_mission_told_deliver_cattle_to_army_rejected', [], "That . . . is unfortunate, {playername}. I shall have to find someone else who's up to the task. Please go now, I've work to do.", 'close_window', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_start', [
      (check_quest_active, 'qst_report_to_army'),
      (quest_slot_eq, 'qst_report_to_army', 2, '$g_talk_troop'),
    ], "Ah, you have arrived at last, {playername}. We've been expecting you. I hope you have brought with you troops of sufficient number and experience.", 'lord_report_to_army_asked', []],

  [anyone|plyr, 'lord_report_to_army_asked', [
      (quest_get_slot, ':var_0', 'qst_report_to_army', 10),
      (call_script, 'script_party_count_fit_for_battle', 'p_main_party'),
      (gt, reg0, ':var_0'),
    ], 'I have a company of good, hardened soldiers with me. We are ready to join you.', 'lord_report_to_army_completed', []],

  [anyone|plyr, 'lord_report_to_army_asked', [], "I don't have the sufficient number of troops yet. I will need some more time.", 'lord_report_to_army_continue', []],

  [anyone, 'lord_report_to_army_completed', [], "Excellent. I will send the word when I have a task for you. For the moment, just follow us and stay close. We'll be moving soon.", 'close_window', [
      (call_script, 'script_end_quest', 'qst_report_to_army'),
      (quest_set_slot, 'qst_report_to_army', 6, '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (setup_quest_text, 'qst_follow_army'),
      (str_store_string, 2, '@{s9} wants you to follow his army until further notice.'),
      (call_script, 'script_start_quest', 'qst_follow_army', '$g_talk_troop'),
      (assign, '$g_player_follow_army_warnings', 0),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_report_to_army_continue', [], "Then you'd better hurry. We'll be moving out soon against the enemy and I need every able hand we can muster.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_start', [
      (check_quest_active, 'qst_follow_army'),
      (faction_slot_eq, '$g_talk_troop_faction', 7, '$g_talk_troop'),
      (eq, '$g_random_army_quest', 'qst_scout_waypoints'),
      (str_store_party_name, 13, '$qst_scout_waypoints_wp_1'),
      (str_store_party_name, 14, '$qst_scout_waypoints_wp_2'),
      (str_store_party_name, 15, '$qst_scout_waypoints_wp_3'),
    ], "{playername}, I need a volunteer to scout the area. We're sorely lacking on information, and I simply must have a better picture of the situation before we can proceed. I want you to go to {s13}, {s14} and {s15} and report back whatever you find.", 'lord_mission_told_scout_waypoints', []],

  [anyone|plyr, 'lord_mission_told_scout_waypoints', [], "You've found your volunteer, sir.", 'lord_mission_told_scout_waypoints_accepted', []],

  [anyone|plyr, 'lord_mission_told_scout_waypoints', [], 'I fear I must decline.', 'lord_mission_told_scout_waypoints_rejected', []],

  [anyone, 'lord_mission_told_scout_waypoints_accepted', [], "Good {man/lass}! Simply pass near {s13}, {s14} and {s15} and check out what's there. Make a note of anything you find and return to me as soon as possible.", 'close_window', [
      (call_script, 'script_end_quest', 'qst_follow_army'),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_party_name_link, 13, '$qst_scout_waypoints_wp_1'),
      (str_store_party_name_link, 14, '$qst_scout_waypoints_wp_2'),
      (str_store_party_name_link, 15, '$qst_scout_waypoints_wp_3'),
      (setup_quest_text, '$g_random_army_quest'),
      (str_store_string, 2, '@{s9} asked you to scout {s13}, {s14} and {s15}, then report back.'),
      (call_script, 'script_start_quest', '$g_random_army_quest', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_mission_told_scout_waypoints_rejected', [], "Hm. I'm disappointed, {playername}. Very disappointed. We'll talk later, I need to go and find somebody to scout for us.", 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_generic_mission_thank', [], 'You have been most helpful, {playername}. My thanks.', 'lord_generic_mission_completed', []],

  [anyone|plyr, 'lord_generic_mission_completed', [], 'It was an honour to serve.', 'lord_pretalk', []],

  [anyone, 'lord_start', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (troop_get_slot, ':var_0', '$g_talk_troop', 21),
      (gt, ':var_0', 0),
      (assign, reg1, ':var_0'),
    ], 'I think you owe me {reg1} yen, {playername}. Do you intend to pay your debt anytime soon?', 'lord_pay_debt_2', []],

  [anyone|plyr, 'lord_pay_debt_2', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 21),
      (store_troop_gold, ':var_1', 'trp_player'),
      (neg|gt, ':var_0', ':var_1'),
    ], 'That is why I came, {s65}. Here it is, every yen I owe you.', 'lord_pay_debt_3_1', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 21),
      (troop_remove_gold, 'trp_player', ':var_0'),
      (troop_set_slot, '$g_talk_troop', 21, 0),
    ]],

  [anyone|plyr, 'lord_pay_debt_2', [], "Alas, I don't have sufficient funds, {s65}. But I'll pay you soon enough.", 'lord_pay_debt_3_2', []],

  [anyone, 'lord_pay_debt_3_1', [], 'Ah, excellent. You are a {man/woman} of honour, {playername}. I am satisfied, yopur debt to me has been paid in full.', 'lord_pretalk', []],

  [anyone, 'lord_pay_debt_3_2', [], "Well, don't keep me waiting much longer.", 'lord_pretalk', []],

  [anyone, 'lord_start', [
      (party_slot_eq, '$g_encountered_party', 7, '$g_talk_troop'),
      (ge, '$g_talk_troop_faction_relation', 0),
      (neg|eq, '$g_ransom_offer_rejected', 1),
      (neg|ge, '$g_encountered_party_2', 0),
      (hero_can_join_as_prisoner, '$g_encountered_party'),
      (store_random_in_range, ':var_0', 0, 100),
      (neg|ge, ':var_0', 10),
      (party_get_num_prisoner_stacks, ':var_1', 'p_main_party'),
      (assign, '$prisoner_lord_to_buy', -1),
      (try_for_range, ':var_2', 0, ':var_1'),
        (party_prisoner_stack_get_troop_id, ':var_3', 'p_main_party', ':var_2'),
        (troop_slot_eq, ':var_3', 2, 2),
        (store_troop_faction, ':var_4', ':var_3'),
        (store_relation, ':var_5', ':var_4', '$g_talk_troop_faction'),
        (neg|ge, ':var_5', 0),
        (assign, '$prisoner_lord_to_buy', ':var_3'),
      (try_end),
      (gt, '$prisoner_lord_to_buy', 0),
      (assign, ':var_6', 1),
      (try_begin),
        (check_quest_active, 'qst_capture_enemy_hero'),
        (store_troop_faction, ':var_7', '$prisoner_lord_to_buy'),
        (quest_slot_eq, 'qst_capture_enemy_hero', 3, ':var_7'),
        (assign, ':var_6', 0),
      (try_end),
      (eq, ':var_6', 1),
      (str_store_troop_name, 3, '$prisoner_lord_to_buy'),
      (assign, reg5, '$prisoner_lord_to_buy'),
      (call_script, 'script_calculate_ransom_amount_for_troop', '$prisoner_lord_to_buy'),
      (assign, reg6, reg0),
      (val_div, reg6, 2),
      (assign, '$temp', reg6),
    ], 'I heard that you have captured our enemy {s3} and he is with you at the moment. I can pay you {reg6} yen for him if you want to get rid of him. You can wait for his family to pay his ransom of course, but there is no telling how long that will take, eh?', 'lord_buy_prisoner', []],

  [anyone|plyr, 'lord_buy_prisoner', [], "I accept your offer. I'll leave {s3} to you for {reg6} yen.", 'lord_buy_prisoner_accept', []],

  [anyone|plyr, 'lord_buy_prisoner', [], "I fear I can't accept your offer.", 'lord_buy_prisoner_deny', [
      (assign, '$g_ransom_offer_rejected', 1),
    ]],

  [anyone, 'lord_buy_prisoner_accept', [], "Excellent! Here's your {reg6} yen. I'll send some men to take him to our prison with due haste.", 'lord_pretalk', [
      (remove_troops_from_prisoners, '$prisoner_lord_to_buy', 1),
      (call_script, 'script_troop_add_gold', 'trp_player', '$temp'),
      (party_add_prisoners, '$g_encountered_party', '$prisoner_lord_to_buy', 1),
      (troop_set_slot, '$prisoner_lord_to_buy', 8, '$g_encountered_party'),
    ]],

  [anyone, 'lord_buy_prisoner_deny', [], "Mmm. As you wish, {playername}, but you'll not get a better offer. Take it from me.", 'lord_pretalk', []],

  [anyone, 'lord_start', [], 'What is it?', 'lord_talk', []],

  [anyone, 'lord_pretalk', [], 'Anything else?', 'lord_talk', []],

  [anyone, 'hero_pretalk', [], 'Anything else?', 'lord_talk', []],

  [anyone|plyr, 'lord_talk', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (check_quest_active, 'qst_lend_companion'),
      (quest_slot_eq, 'qst_lend_companion', 6, '$g_talk_troop'),
      (store_current_day, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_lend_companion', 10),
      (ge, ':var_0', ':var_1'),
      (quest_get_slot, ':var_2', 'qst_lend_companion', 2),
      (str_store_troop_name, 14, ':var_2'),
      (troop_get_type, reg3, ':var_2'),
    ], 'I should like {s14} returned to me, {s65}, if you no longer require {reg3?her:his} services.', 'lord_lend_companion_end', []],

  [anyone, 'lord_lend_companion_end', [
      (neg|hero_can_join, 'p_main_party'),
    ], "You've too many men in your company already, {playername}. You could not lead any more at the moment.", 'lord_pretalk', []],

  [anyone, 'lord_lend_companion_end', [], "Certainly, {playername}. {reg3?She:He} is a bright {reg3?girl:fellow}, you're a lucky {man/woman} to have such worthy companions.", 'lord_pretalk', [
      (quest_get_slot, ':var_0', 'qst_lend_companion', 2),
      (party_add_members, 'p_main_party', ':var_0', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
      (add_xp_as_reward, 100),
      (call_script, 'script_end_quest', 'qst_lend_companion'),
      (str_store_troop_name, 14, ':var_0'),
      (troop_get_type, reg3, ':var_0'),
    ]],

  [anyone|plyr, 'lord_talk', [
      (check_quest_active, 'qst_collect_debt'),
      (quest_slot_eq, 'qst_collect_debt', 11, 0),
      (quest_get_slot, ':var_0', 'qst_collect_debt', 2),
      (eq, '$g_talk_troop', ':var_0'),
      (quest_get_slot, ':var_1', 'qst_collect_debt', 6),
      (str_store_troop_name, 1, ':var_1'),
    ], "I've come to collect the debt you owe to {s1}.", 'lord_ask_to_collect_debt', [
      (assign, '$g_convince_quest', 'qst_collect_debt'),
    ]],

  [anyone, 'lord_ask_to_collect_debt', [], "Oh. Well, {s1} did lend me some silver a ways back, but I've done him many favours in the past and I consider that money as my due payment.", 'lord_ask_to_collect_debt_2', []],

  [anyone|plyr, 'lord_ask_to_collect_debt_2', [], '{s1} considers it a debt. He asked me to speak to you on his behalf.', 'convince_begin', []],

  [anyone|plyr, 'lord_ask_to_collect_debt_2', [], 'Then I will not press the matter any further.', 'lord_pretalk', []],

  [anyone, 'convince_accept', [
      (check_quest_active, 'qst_collect_debt'),
      (quest_slot_eq, 'qst_collect_debt', 2, '$g_talk_troop'),
      (quest_get_slot, ':var_0', 'qst_collect_debt', 6),
      (str_store_troop_name, 8, ':var_0'),
      (quest_get_slot, reg10, 'qst_collect_debt', 10),
    ], 'My debt to {s8} has long been overdue and was a source of great discomfort to me. Thank you for accepting to take the money to him. Please give him these {reg10} yen and thank him on my behalf.', 'close_window', [
      (call_script, 'script_troop_add_gold', 'trp_player', reg10),
      (quest_set_slot, 'qst_collect_debt', 11, 1),
      (call_script, 'script_succeed_quest', 'qst_collect_debt'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'lord_talk', [
      (check_quest_active, 'qst_persuade_lords_to_make_peace'),
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 2),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 4),
      (this_or_next|eq, ':var_0', '$g_talk_troop'),
      (eq, ':var_1', '$g_talk_troop'),
      (quest_get_slot, ':var_2', 'qst_persuade_lords_to_make_peace', 3),
      (quest_get_slot, ':var_3', 'qst_persuade_lords_to_make_peace', 15),
      (str_store_faction_name, 12, ':var_2'),
      (str_store_faction_name, 13, ':var_3'),
    ], "Please, {s64}, it's time to end this war between {s12} and {s13}.", 'lord_ask_to_make_peace', [
      (assign, '$g_convince_quest', 'qst_persuade_lords_to_make_peace'),
    ]],

  [anyone, 'lord_ask_to_make_peace', [], "Eh? I'm not sure I heard you right, {playername}. War is not easily forgotten by either side of the conflict, and I have a very long memory. Why should I take any interest in brokering peace with those dogs?", 'lord_ask_to_make_peace_2', []],

  [anyone|plyr, 'lord_ask_to_make_peace_2', [], 'Perhaps I can talk you into it...', 'convince_begin', []],

  [anyone|plyr, 'lord_ask_to_make_peace_2', [], 'Never mind, peace can wait for now.', 'lord_pretalk', []],

  [anyone, 'convince_accept', [
      (check_quest_active, 'qst_persuade_lords_to_make_peace'),
      (this_or_next|quest_slot_eq, 'qst_persuade_lords_to_make_peace', 2, '$g_talk_troop'),
      (quest_slot_eq, 'qst_persuade_lords_to_make_peace', 4, '$g_talk_troop'),
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 15),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 3),
      (str_store_faction_name, 12, ':var_0'),
      (str_store_faction_name, 13, ':var_1'),
      (try_begin),
        (eq, ':var_0', '$g_talk_troop_faction'),
        (str_store_faction_name, 14, ':var_1'),
      (else_try),
        (str_store_faction_name, 14, ':var_0'),
      (try_end),
    ], "You... have convinced me, {playername}. Very well then, you've my blessing to bring a peace offer to {s14}. I cannot guarantee they will accept it, but on the off-chance they do, I will stand by it.", 'close_window', [
      (store_mul, ':var_0', '$g_talk_troop', -1),
      (try_begin),
        (quest_slot_eq, 'qst_persuade_lords_to_make_peace', 2, '$g_talk_troop'),
        (quest_set_slot, 'qst_persuade_lords_to_make_peace', 2, ':var_0'),
      (else_try),
        (quest_set_slot, 'qst_persuade_lords_to_make_peace', 4, ':var_0'),
      (try_end),
      (quest_set_slot, 'qst_persuade_lords_to_make_peace', 19, 1500),
      (assign, '$g_leave_encounter', 1),
      (neg|quest_slot_ge, 'qst_persuade_lords_to_make_peace', 2, 0),
      (neg|quest_slot_ge, 'qst_persuade_lords_to_make_peace', 4, 0),
      (call_script, 'script_succeed_quest', 'qst_persuade_lords_to_make_peace'),
    ]],

  [anyone|plyr, 'lord_talk', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (check_quest_active, 'qst_duel_for_lady'),
      (neg|check_quest_concluded, 'qst_duel_for_lady'),
      (quest_slot_eq, 'qst_duel_for_lady', 2, '$g_talk_troop'),
      (quest_get_slot, ':var_0', 'qst_duel_for_lady', 6),
      (str_store_troop_name, 1, ':var_0'),
    ], 'I want you to take back your accusations against {s1}.', 'lord_challenge_duel_for_lady', []],

  [anyone, 'lord_challenge_duel_for_lady', [], 'What accusations? Everyone knows that she beds her stable boys and anyone else she can lay hands on while her husband is away. I merely repeat the words of many.', 'lord_challenge_duel_for_lady_2', []],

  [anyone|plyr, 'lord_challenge_duel_for_lady_2', [], 'You will recant these lies, sirrah, or prove them against my sword!', 'lord_challenge_duel_for_lady_3', []],

  [anyone|plyr, 'lord_challenge_duel_for_lady_2', [], 'If you say so...', 'lord_pretalk', []],

  [anyone, 'lord_challenge_duel_for_lady_3', [], 'You are challenging me to a duel? How droll! As you wish, {playername}, it will be good sport to bash your head in.', 'close_window', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -20),
      (assign, '$g_leave_encounter', 1),
      (try_begin),
        (is_between, '$g_encountered_party', 'p_town_1', 'p_castle_1'),
        (party_get_slot, ':var_0', '$g_encountered_party', 16),
      (else_try),
        (assign, ':var_1', 100000),
        (assign, ':var_2', -1),
        (try_for_range, ':var_3', 'p_town_1', 'p_castle_1'),
          (store_distance_to_party_from_party, ':var_4', ':var_3', 'p_main_party'),
          (neg|ge, ':var_4', ':var_1'),
          (assign, ':var_1', ':var_4'),
          (assign, ':var_2', ':var_3'),
        (try_end),
        (party_get_slot, ':var_0', ':var_2', 16),
      (try_end),
      (modify_visitors_at_site, ':var_0'),
      (reset_visitors),
      (set_visitor, 0, 'trp_player'),
      (set_visitor, 1, '$g_talk_troop'),
      (set_jump_mission, 'mt_arena_challenge_fight'),
      (jump_to_scene, ':var_0'),
      (try_begin),
        (neg|eq, '$talk_context', 1),
        (jump_to_menu, 'mnu_arena_duel_fight'),
      (try_end),
    ]],

  [anyone|plyr, 'lord_talk', [
      (check_quest_active, 'qst_deliver_message'),
      (quest_get_slot, ':var_0', 'qst_deliver_message', 2),
      (eq, '$g_talk_troop', ':var_0'),
      (quest_get_slot, ':var_1', 'qst_deliver_message', 6),
      (str_store_troop_name, 9, ':var_1'),
    ], 'I bring a message from {s9}.', 'lord_message_delivered', []],

  [anyone, 'lord_message_delivered', [], "Oh? Let me see that... Well well well! It was good of you to bring me this, {playername}. Take my seal as proof that I've received it, and give my regards to {s9} when you see him again.", 'lord_pretalk', [
      (call_script, 'script_end_quest', 'qst_deliver_message'),
      (quest_get_slot, ':var_0', 'qst_deliver_message', 6),
      (str_store_troop_name, 9, ':var_0'),
      (call_script, 'script_change_player_relation_with_troop', ':var_0', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
    ]],

  [anyone|plyr, 'lord_talk', [
      (check_quest_active, 'qst_deliver_message_to_enemy_lord'),
      (quest_get_slot, ':var_0', 'qst_deliver_message_to_enemy_lord', 2),
      (eq, '$g_talk_troop', ':var_0'),
      (quest_get_slot, ':var_1', 'qst_deliver_message_to_enemy_lord', 6),
      (str_store_troop_name, 9, ':var_1'),
    ], 'I bring a message from {s9}.', 'lord_message_delivered_enemy', []],

  [anyone, 'lord_message_delivered_enemy', [], "Oh? Let me see that... Hmmm. It was good of you to bring me this, {playername}. Take my seal as proof that I've received it, with my thanks.", 'close_window', [
      (call_script, 'script_end_quest', 'qst_deliver_message_to_enemy_lord'),
      (quest_get_slot, ':var_0', 'qst_deliver_message_to_enemy_lord', 6),
      (call_script, 'script_change_player_relation_with_troop', ':var_0', 3),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'lord_talk', [
      (check_quest_active, 'qst_deliver_message_to_prisoner_lord'),
      (quest_slot_eq, 'qst_deliver_message_to_prisoner_lord', 2, '$g_talk_troop'),
      (quest_get_slot, ':var_0', 'qst_deliver_message_to_prisoner_lord', 6),
      (str_store_troop_name, 11, ':var_0'),
    ], 'I bring a message from {s11}.', 'lord_deliver_message_prisoner', [
      (call_script, 'script_end_quest', 'qst_deliver_message_to_prisoner_lord'),
    ]],

  [anyone, 'lord_deliver_message_prisoner', [], 'Can it be true? Oh, thank you kindly, {playername}! You have brought hope and some small ray of light to these bleak walls. Perhaps one day I will be able to repay you.', 'lord_deliver_message_prisoner_2', []],

  [anyone|plyr, 'lord_deliver_message_prisoner_2', [], " 'Twas the least I could do, {s65}.", 'lord_deliver_message_prisoner_2a', []],

  [anyone, 'lord_deliver_message_prisoner_2a', [], "You've no idea how grateful I am, {playername}. A thousand thanks and more.", 'close_window', []],

  [anyone|plyr, 'lord_deliver_message_prisoner_2', [], "Worry not, {s65}. You'll have ample opportunity once you are free again.", 'lord_deliver_message_prisoner_2b', []],

  [anyone, 'lord_deliver_message_prisoner_2b', [], 'Hah, of course, {playername}. My eternal thanks go with you.', 'close_window', []],

  [anyone|plyr, 'lord_talk', [
      (troop_slot_ge, '$g_talk_troop', 8, 0),
      (check_quest_active, 'qst_rescue_lord_by_replace'),
      (quest_slot_eq, 'qst_rescue_lord_by_replace', 2, '$g_talk_troop'),
      (neg|check_quest_succeeded, 'qst_rescue_lord_by_replace'),
    ], 'Fear not, I am here to rescue you.', 'lord_rescue_by_replace_offer', []],

  [anyone, 'lord_rescue_by_replace_offer', [], 'By God, are you serious? What is your plan?', 'lord_rescue_by_replace_offer_2', []],

  [anyone|plyr, 'lord_rescue_by_replace_offer_2', [], "A simple ruse, {s65}. If we exchange garments, I shall take your place here in prison, while you make your escape disguised as myself. I paid the guards a handsome bribe, with which I am sure they have already purchased half the wine stocks of the nearest tavern. With some luck they'll soon get so drunk they'd have trouble recognising their own mothers, let alone telling one of us from the other. At least not until you are safely away.", 'lord_rescue_by_replace_offer_3', []],

  [anyone, 'lord_rescue_by_replace_offer_3', [], "Hmm, it might just work... But what of you, my {friend/lady}? The guards won't take kindly to this trickery. You may end up spending some time in this cell yourself.", 'lord_rescue_by_replace_offer_4', []],

  [anyone|plyr, 'lord_rescue_by_replace_offer_4', [], 'Not to worry, {s65}. The place is already starting to grow on me.', 'lord_rescue_by_replace_offer_5a', []],

  [anyone|plyr, 'lord_rescue_by_replace_offer_4', [], 'I shall be fine as long there is an ample reward waiting at the end.', 'lord_rescue_by_replace_offer_5b', []],

  [anyone, 'lord_rescue_by_replace_offer_5a', [], "You are a brave soul indeed. I won't forget this.", 'lord_rescue_by_replace_offer_6', []],

  [anyone, 'lord_rescue_by_replace_offer_5b', [], 'Of course, my {friend/lady}, of course! Come to me when you have regained your freedom, and perhaps I shall be able to repay the debt I owe you.', 'lord_rescue_by_replace_offer_6', []],

  [anyone|plyr, 'lord_rescue_by_replace_offer_6', [], 'Quickly, {s65}, let us change garments. It is past time you were away from here.', 'close_window', [
      (call_script, 'script_succeed_quest', 'qst_rescue_lord_by_replace'),
      (quest_get_slot, ':var_0', 'qst_rescue_lord_by_replace', 2),
      (quest_get_slot, ':var_1', 'qst_rescue_lord_by_replace', 1),
      (party_remove_prisoners, ':var_1', ':var_0', 1),
      (troop_set_slot, ':var_0', 8, -1),
      (assign, '$auto_menu', -1),
      (assign, '$capturer_party', '$g_encountered_party'),
      (jump_to_menu, 'mnu_captivity_rescue_lord_taken_prisoner'),
      (finish_mission),
    ]],

  [anyone|plyr, 'lord_talk', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (eq, '$players_oath_renounced_against_kingdom', '$g_talk_troop_faction'),
      (str_store_faction_name, 4, '$g_talk_troop_faction'),
    ], '{s66}, I wish to restore my old oath to {s4}.', 'lord_ask_pardon_after_oath_renounced', []],

  [anyone, 'lord_ask_pardon_after_oath_renounced', [
      (faction_get_slot, ':var_0', '$g_talk_troop_faction', 10),
      (neg|eq, ':var_0', '$g_talk_troop'),
      (str_store_troop_name, 4, ':var_0'),
    ], 'That is too great a matter for me to decide, {playername}. You should seek out {s4}. Such clemency is his alone to grant or deny.', 'lord_pretalk', []],

  [anyone, 'lord_ask_pardon_after_oath_renounced', [
      (assign, ':var_0'),
      (try_for_range, ':var_1', 'p_town_1', 'p_village_1'),
        (store_faction_of_party, ':var_2', ':var_1'),
        (eq, ':var_2', 'fac_player_supporters_faction'),
        (party_slot_eq, ':var_1', 155, '$g_talk_troop_faction'),
        (val_add, ':var_0', 1),
      (try_end),
      (store_mul, ':var_3', ':var_0', 500),
      (store_current_hours, ':var_4'),
      (val_sub, ':var_4', '$players_oath_renounced_begin_time'),
      (val_add, ':var_3', ':var_4'),
      (try_begin),
        (gt, ':var_3', 800),
        (assign, ':var_5', -1),
        (try_begin),
          (gt, ':var_3', 1500),
          (try_begin),
            (eq, '$players_oath_renounced_given_center', 0),
            (store_random_in_range, ':var_5', 0, ':var_0'),
          (try_end),
        (else_try),
          (assign, '$players_oath_renounced_given_center', 0),
        (try_end),
        (assign, ':var_6', 0),
        (try_for_range, ':var_1', 'p_town_1', 'p_village_1'),
          (store_faction_of_party, ':var_2', ':var_1'),
          (eq, ':var_2', 'fac_player_supporters_faction'),
          (party_slot_eq, ':var_1', 155, '$g_talk_troop_faction'),
          (try_begin),
            (eq, ':var_5', 0),
            (assign, '$players_oath_renounced_given_center', ':var_1'),
          (else_try),
            (neg|eq, '$players_oath_renounced_given_center', ':var_1'),
            (try_begin),
              (eq, ':var_6', 0),
              (str_store_party_name, 17, ':var_1'),
            (else_try),
              (eq, ':var_6', 1),
              (str_store_party_name, 16, ':var_1'),
              (str_store_string, 17, '@{s16} and {s17}'),
            (else_try),
              (str_store_party_name, 16, ':var_1'),
              (str_store_string, 17, '@{s16}, {s17}'),
            (try_end),
            (val_add, ':var_6', 1),
          (try_end),
          (val_sub, ':var_5', 1),
        (try_end),
        (try_begin),
          (eq, ':var_6', 0),
          (str_store_string, 11, "@Very well, I will accept you back into my ranks, if you're ready to swear your solemn oath once more."),
          (assign, '$players_oath_renounced_terms_state', 1),
        (else_try),
          (str_store_string, 11, '@A pardon will only be possible if you are willing to cede {s17} to me. Do you agree my terms?'),
          (assign, '$players_oath_renounced_terms_state', 2),
        (try_end),
      (else_try),
        (str_store_string, 11, '@No. There is no chance of peace between us, I am not interested.'),
        (assign, '$players_oath_renounced_terms_state', 0),
      (try_end),
    ], '{s11}.', 'lord_ask_pardon_terms', []],

  [anyone|plyr, 'lord_ask_pardon_terms', [
      (eq, '$players_oath_renounced_terms_state', 0),
    ], 'As you like, {s65}. I will accept your judgment.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_ask_pardon_terms', [
      (eq, '$players_oath_renounced_terms_state', 0),
    ], 'A shame, {s65}. A shame.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_ask_pardon_terms', [
      (eq, '$players_oath_renounced_terms_state', 0),
    ], 'Very well, go and die without me.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_ask_pardon_terms', [
      (eq, '$players_oath_renounced_terms_state', 1),
    ], 'Aye, I am ready.', 'lord_ask_pardon_after_renounce_peace', []],

  [anyone|plyr, 'lord_ask_pardon_terms', [
      (eq, '$players_oath_renounced_terms_state', 1),
    ], "On second thought, no. I don't wish to be in your service again.", 'lord_ask_pardon_terms_rejected', []],

  [anyone|plyr, 'lord_ask_pardon_terms', [
      (eq, '$players_oath_renounced_terms_state', 2),
    ], 'Aye, I agree to those terms.', 'lord_ask_pardon_after_renounce_peace', []],

  [anyone|plyr, 'lord_ask_pardon_terms', [
      (eq, '$players_oath_renounced_terms_state', 2),
    ], 'That is too high a price, {s65}. I must decline.', 'lord_ask_pardon_terms_rejected', []],

  [anyone, 'lord_ask_pardon_after_renounce_peace', [], 'Excellent. Though you strayed from us, {playername}, it gladdens all our hearts that you have found your way back to the right path. I hereby restore your homage to me. Rise once more as an honoured {man/warrior} in my service.', 'lord_pretalk', [
      (try_for_range, ':var_0', 'p_town_1', 'p_village_1'),
        (store_faction_of_party, ':var_1', ':var_0'),
        (eq, ':var_1', 'fac_player_supporters_faction'),
        (party_slot_eq, ':var_0', 155, '$g_talk_troop_faction'),
        (neg|eq, ':var_0', '$players_oath_renounced_given_center'),
        (call_script, 'script_give_center_to_faction', ':var_0', '$g_talk_troop_faction'),
      (try_end),
      (call_script, 'script_player_join_faction', '$g_talk_troop_faction'),
      (assign, '$player_has_homage', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
    ]],

  [anyone, 'lord_ask_pardon_terms_rejected', [], 'Then get out of my sight, traitor! Begone with you, and do not come back!', 'close_window', [
      (assign, '$g_leave_encounter', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -5),
    ]],

  [anyone|plyr, 'lord_talk', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (neg|ge, '$g_talk_troop_faction_relation', 0),
      (this_or_next|eq, '$players_kingdom', 0),
      (eq, '$players_kingdom', 'fac_player_supporters_faction'),
      (neg|eq, '$players_oath_renounced_against_kingdom', '$g_talk_troop_faction'),
      (assign, ':var_0', 1),
      (try_begin),
        (gt, '$supported_pretender', 0),
        (eq, '$supported_pretender_old_faction', '$g_talk_troop_faction'),
        (assign, ':var_0', 0),
      (try_end),
      (eq, ':var_0', 1),
      (str_store_faction_name, 4, '$g_talk_troop_faction'),
    ], 'I wish to make peace with {s4}.', 'lord_ask_pardon', []],

  [anyone, 'lord_ask_pardon', [
      (neg|ge, '$g_talk_troop_relation', -10),
    ], 'Do you indeed, {playername}? Then go and trip on your sword. Give us all peace.', 'lord_pretalk', []],

  [anyone, 'lord_ask_pardon', [
      (assign, ':var_0', 0),
      (try_for_range, ':var_1', 'p_town_1', 'p_salt_mine'),
        (store_faction_of_party, ':var_2', ':var_1'),
        (eq, ':var_2', 'fac_player_supporters_faction'),
        (assign, ':var_0', 1),
      (try_end),
      (eq, ':var_0', 1),
    ], '{playername}, you are a {lord/lady} without a master, holding lands in your name, without having allegience to any kingdom. As long as that continues, no king in Osaka would accept a lasting peace with you.', 'lord_pretalk', []],

  [anyone, 'lord_ask_pardon', [
      (store_sub, ':var_0', 4, '$g_talk_troop_faction_relation'),
      (val_mul, ':var_0', ':var_0'),
      (store_mul, reg16, ':var_0', 10),
    ], "Hmm. I could use my considerable influence to arrange a pardon for you, {playername}, but there are some who see you as an enemy and will not be satisfied unless you pay tribute. All in all, you'd need to bring no less than {reg16} yen to make any friends in {s4}.", 'lord_ask_pardon_2', []],

  [anyone|plyr, 'lord_ask_pardon_2', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', reg16),
    ], 'I have the money here. {reg16} yen.', 'lord_ask_pardon_tribue_accept', []],

  [anyone|plyr, 'lord_ask_pardon_2', [], 'I fear I cannot pay that much.', 'lord_ask_pardon_tribue_deny', []],

  [anyone, 'lord_ask_pardon_tribue_accept', [], "Excellent, {playername}. I'll use the coin to smooth the feathers of those that can oppose your pardon, and I'm sure that word will soon spread that you are no longer an enemy of {s4}.", 'close_window', [
      (troop_remove_gold, 'trp_player', reg16),
      (try_begin),
        (eq, '$players_kingdom', 0),
        (call_script, 'script_set_player_relation_with_faction', '$g_talk_troop_faction', 0),
      (else_try),
        (call_script, 'script_diplomacy_start_peace_between_kingdoms', '$g_talk_troop_faction', '$players_kingdom'),
      (try_end),
      (assign, '$g_leave_town_outside', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_ask_pardon_tribue_deny', [], "Then there's nothing I can do for you, {playername}. No silver, no pardon.", 'lord_pretalk', []],

  [anyone|plyr, 'lord_talk', [
      (store_partner_quest, ':var_0'),
      (ge, ':var_0', 0),
    ], 'About the task you gave me...', 'lord_active_mission_1', []],

  [anyone|plyr, 'lord_talk', [
      (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (eq, '$players_kingdom', '$g_talk_troop_faction'),
      (eq, '$player_has_homage', 0),
      (gt, '$mercenary_service_accumulated_pay', 0),
    ], '{s67}, I humbly request the weekly payment for my service.', 'lord_pay_mercenary', []],

  [anyone, 'lord_pay_mercenary', [
      (assign, reg8, '$mercenary_service_accumulated_pay'),
    ], 'Hmm, let me see... According to my ledgers, we owe you {reg8} yen for your work. Here you are.', 'lord_pay_mercenary_2', [
      (troop_add_gold, 'trp_player', '$mercenary_service_accumulated_pay'),
      (assign, '$mercenary_service_accumulated_pay', 0),
    ]],

  [anyone|plyr, 'lord_pay_mercenary_2', [], 'Thank you, sir.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_talk', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (ge, '$g_talk_troop_faction_relation', 0),
      (store_partner_quest, ':var_0'),
      (neg|ge, ':var_0', 0),
    ], 'Any jobs going?', 'lord_request_mission_ask', []],

  [anyone|plyr, 'lord_talk', [
      (neg|gt, '$talk_context', 2),
      (ge, '$g_talk_troop_faction_relation', 0),
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (neg|eq, '$players_kingdom', '$g_talk_troop_faction'),
      (store_partner_quest, ':var_0'),
      (neg|eq, ':var_0', 'qst_join_faction'),
    ], '{s66}, I want to be your bestest mate!', 'lord_ask_enter_service', []],

  [anyone|plyr, 'lord_talk', [
      (neg|gt, '$talk_context', 2),
      (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (eq, '$players_kingdom', '$g_talk_troop_faction'),
      (eq, '$player_has_homage', 0),
      (store_partner_quest, ':var_0'),
      (neg|eq, ':var_0', 'qst_join_faction'),
    ], '{s66}, I will stick up for you if any bastard messes, and aw that.', 'lord_ask_enter_service', []],

  [anyone|plyr, 'lord_talk', [
      (neg|gt, '$talk_context', 2),
      (ge, '$g_talk_troop_faction_relation', 0),
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (eq, '$players_kingdom', '$g_talk_troop_faction'),
      (eq, '$player_has_homage', 1),
    ], "{s66}, I'm fucking sick of you, ya arsehole.", 'lord_ask_leave_service', []],

  [anyone|plyr, 'lord_talk', [
      (eq, 1, 0),
      (neg|gt, '$talk_context', 2),
      (ge, '$g_talk_troop_faction_relation', 0),
    ], 'I have an offer for you.', 'lord_talk_preoffer', []],

  [anyone|plyr, 'lord_talk', [
      (eq, '$g_talk_troop_faction', 'fac_player_supporters_faction'),
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
    ], 'I want to give some troops to you.', 'lord_give_troops', []],

  [anyone, 'lord_give_troops', [], 'Well, I could use some good soldiers. Thank you.', 'lord_pretalk', [
      (change_screen_give_members),
    ]],

  [anyone|plyr, 'lord_talk', [
      (eq, '$g_talk_troop_faction', '$players_kingdom'),
      (faction_slot_eq, '$players_kingdom', 7, 'trp_player'),
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
    ], 'I have a new task for you.', 'lord_give_order_ask', []],

  [anyone, 'lord_give_order_ask', [], 'Yes?', 'lord_give_order', []],

  [anyone|plyr, 'lord_give_order', [], 'Follow me.', 'lord_give_order_answer', [
      (assign, '$temp', 11),
      (assign, '$temp_2', 'p_main_party'),
    ]],

  [anyone|plyr, 'lord_give_order', [], 'Go to...', 'lord_give_order_details_ask', [
      (assign, '$temp', 7),
    ]],

  [anyone|plyr, 'lord_give_order', [], 'Raid around the village of...', 'lord_give_order_details_ask', [
      (assign, '$temp', 5),
    ]],

  [anyone|plyr, 'lord_give_order', [], 'Patrol around...', 'lord_give_order_details_ask', [
      (assign, '$temp', 4),
    ]],

  [anyone|plyr, 'lord_give_order', [
      (neg|troop_slot_eq, '$g_talk_troop', 16, -1),
    ], "I won't need you for some time. You are free to do as you like.", 'lord_give_order_stop', []],

  [anyone|plyr, 'lord_give_order', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'lord_give_order_details_ask', [], 'Where?', 'lord_give_order_details', []],

  [77823, 'lord_give_order_details', [
      (store_repeat_object, ':var_0'),
      (store_faction_of_party, ':var_1', ':var_0'),
      (store_relation, ':var_2', ':var_1', '$players_kingdom'),
      (assign, ':var_3', 0),
      (try_begin),
        (eq, '$temp', 7),
        (try_begin),
          (this_or_next|party_slot_eq, ':var_0', 0, 2),
          (party_slot_eq, ':var_0', 0, 3),
          (eq, ':var_1', '$players_kingdom'),
          (assign, ':var_3', 1),
        (try_end),
      (else_try),
        (eq, '$temp', 5),
        (try_begin),
          (party_slot_eq, ':var_0', 0, 4),
          (neg|ge, ':var_2', 0),
          (assign, ':var_3', 1),
        (try_end),
      (else_try),
        (eq, '$temp', 4),
        (try_begin),
          (eq, ':var_1', '$players_kingdom'),
          (is_between, ':var_0', 'p_town_1', 'p_salt_mine'),
          (assign, ':var_3', 1),
        (try_end),
      (try_end),
      (eq, ':var_3', 1),
      (neg|eq, ':var_0', '$g_encountered_party'),
      (str_store_party_name, 1, ':var_0'),
    ], '{s1}', 'lord_give_order_answer', [
      (store_repeat_object, '$temp_2'),
    ]],

  [anyone|plyr, 'lord_give_order_details', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'lord_give_order_stop', [], 'All right. I will do that.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 16, -1),
      (troop_set_slot, '$g_talk_troop', 17, -1),
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (try_begin),
        (gt, ':var_0', 0),
        (call_script, 'script_party_set_ai_state', ':var_0', -1, -1),
        (party_set_slot, ':var_0', 30, -1),
      (try_end),
    ]],

  [anyone, 'lord_give_order_answer', [
      (assign, ':var_0', 0),
      (try_begin),
        (troop_slot_ge, '$g_talk_troop', 58, 60),
        (assign, ':var_0', 1),
      (else_try),
        (troop_slot_ge, '$g_talk_troop', 58, 10),
        (neg|troop_slot_eq, '$g_talk_troop', 16, -1),
        (assign, ':var_0', 1),
      (try_end),
      (troop_get_slot, ':var_1', '$g_talk_troop', 10),
      (this_or_next|neg|gt, ':var_1', 0),
      (eq, ':var_0', 0),
    ], 'I am sorry. I need to attend my own business at the moment.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 16, -1),
      (troop_set_slot, '$g_talk_troop', 17, -1),
    ]],

  [266239, 'lord_give_order_answer', [], '.', 'lord_give_order_answer_2', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (call_script, 'script_party_set_ai_state', ':var_0', '$temp', '$temp_2'),
      (try_begin),
        (eq, '$temp', 11),
        (party_set_slot, ':var_0', 30, '$temp_2'),
      (else_try),
        (party_set_slot, ':var_0', 30, -1),
      (try_end),
      (troop_set_slot, '$g_talk_troop', 16, '$temp'),
      (troop_set_slot, '$g_talk_troop', 17, '$temp_2'),
      (call_script, 'script_recalculate_ai_for_troop', '$g_talk_troop'),
    ]],

  [anyone, 'lord_give_order_answer_2', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (party_slot_eq, ':var_0', 4, '$temp'),
      (party_slot_eq, ':var_0', 5, '$temp_2'),
      (assign, '$g_leave_encounter', 1),
    ], 'I will do that.', 'close_window', []],

  [anyone, 'lord_give_order_answer_2', [], 'I am sorry, it is not possible for me to do that.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 16, -1),
      (troop_set_slot, '$g_talk_troop', 17, -1),
    ]],

  [anyone|plyr, 'lord_talk', [
      (eq, '$g_talk_troop_faction', '$players_kingdom'),
      (faction_slot_eq, '$players_kingdom', 7, 'trp_player'),
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (faction_slot_eq, '$players_kingdom', 4, 0),
    ], 'I want to start a new campaign. Let us assemble the army here.', 'lord_give_order_call_to_arms_verify', []],

  [anyone, 'lord_give_order_call_to_arms_verify', [], 'You wish to summon all lords for a new campaign?', 'lord_give_order_call_to_arms_verify_2', []],

  [anyone|plyr, 'lord_give_order_call_to_arms_verify_2', [], 'Yes. We must gather all our forces before we march on the enemy.', 'lord_give_order_call_to_arms', []],

  [anyone|plyr, 'lord_give_order_call_to_arms_verify_2', [], "On second thought, it won't be necessary to summon everyone.", 'lord_pretalk', []],

  [anyone, 'lord_give_order_call_to_arms', [], 'All right then. I will send messengers and tell everyone to come here.', 'lord_pretalk', [
      (faction_set_slot, '$players_kingdom', 4, 1),
      (assign, '$g_recalculate_ais', 1),
    ]],

  [anyone|plyr, 'lord_talk', [
      (eq, '$g_talk_troop_faction', '$players_kingdom'),
      (faction_slot_eq, '$players_kingdom', 7, 'trp_player'),
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (neg|faction_slot_eq, '$players_kingdom', 4, 0),
    ], 'I want to end the campaign and let everyone return home.', 'lord_give_order_disband_army_verify', []],

  [anyone, 'lord_give_order_disband_army_verify', [], 'You want to end the current campaign and release all lords from duty?', 'lord_give_order_disband_army_2', []],

  [anyone|plyr, 'lord_give_order_disband_army_2', [], 'Yes. We no longer need all our forces here.', 'lord_give_order_disband_army', []],

  [anyone|plyr, 'lord_give_order_disband_army_2', [], 'On second thought, it will be better to stay together for now.', 'lord_pretalk', []],

  [anyone, 'lord_give_order_disband_army', [], 'All right. I will let everyone know that they are released from duty.', 'lord_pretalk', [
      (faction_set_slot, '$players_kingdom', 4, 0),
      (try_for_range, ':var_0', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (troop_get_slot, ':var_1', ':var_0', 10),
        (gt, ':var_1', 0),
        (party_slot_eq, ':var_1', 30, 'p_main_party'),
        (call_script, 'script_party_set_ai_state', ':var_1', -1, -1),
        (party_set_slot, ':var_1', 30, -1),
      (try_end),
      (assign, '$g_recalculate_ais', 1),
    ]],

  [anyone|plyr, 'lord_talk', [
      (ge, '$g_talk_troop_faction_relation', 0),
    ], 'I wish to ask you something.', 'lord_talk_ask_something', []],

  [anyone, 'lord_talk_ask_something', [], 'Aye? What is it?', 'lord_talk_ask_something_2', []],

  [anyone|plyr, 'lord_talk_ask_something_2', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
    ], 'I want to know the location of someone.', 'lord_talk_ask_location', []],

  [anyone|plyr, 'lord_talk_ask_something_2', [], 'What are you and your men doing?', 'lord_tell_objective', []],

  [anyone|plyr, 'lord_talk_ask_something_2', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
    ], 'How goes the war?', 'lord_talk_ask_about_war', []],

  [anyone|plyr, 'lord_talk_ask_something_2', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'lord_talk_ask_location', [], 'Very well, I may or may not have an answer for you. About whom do you wish to hear?', 'lord_talk_ask_location_2', []],

  [81919, 'lord_talk_ask_location_2', [
      (store_repeat_object, ':var_0'),
      (neg|eq, '$g_talk_troop', ':var_0'),
      (is_between, ':var_0', 'trp_kingdom_1_lord', 'trp_heroes_end'),
      (this_or_next|troop_slot_eq, ':var_0', 2, 2),
      (troop_slot_eq, ':var_0', 2, 4),
      (store_troop_faction, ':var_1', ':var_0'),
      (eq, '$g_encountered_party_faction', ':var_1'),
      (str_store_troop_name, 1, ':var_0'),
    ], '{s1}', 'lord_talk_ask_location_3', [
      (store_repeat_object, '$hero_requested_to_learn_location'),
    ]],

  [anyone|plyr, 'lord_talk_ask_location_2', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'lord_talk_ask_location_3', [
      (call_script, 'script_update_troop_location_notes', '$hero_requested_to_learn_location', 1),
      (call_script, 'script_get_information_about_troops_position', '$hero_requested_to_learn_location', 0),
    ], '{s1}', 'lord_pretalk', []],

  [anyone, 'lord_talk_ask_about_war', [], '{s12}', 'lord_talk_ask_about_war_2', [
      (assign, ':var_0', 0),
      (try_for_range_backwards, ':var_1', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
        (faction_slot_eq, ':var_1', 21, 0),
        (store_relation, ':var_2', ':var_1', '$g_talk_troop_faction'),
        (neg|ge, ':var_2', 0),
        (try_begin),
          (eq, ':var_0', 0),
          (str_store_faction_name_link, 12, ':var_1'),
        (else_try),
          (eq, ':var_0', 1),
          (str_store_faction_name_link, 11, ':var_1'),
          (str_store_string, 12, '@{s11} and {s12}'),
        (else_try),
          (str_store_faction_name_link, 11, ':var_1'),
          (str_store_string, 12, '@{s11}, {s12}'),
        (try_end),
        (val_add, ':var_0', 1),
      (try_end),
      (try_begin),
        (eq, ':var_0', 0),
        (str_store_string, 12, '@We are not at war with anyone.'),
      (else_try),
        (str_store_string, 12, '@We are at war with {s12}.'),
      (try_end),
    ]],

  [73727, 'lord_talk_ask_about_war_2', [
      (store_repeat_object, ':var_0'),
      (is_between, ':var_0', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
      (faction_slot_eq, ':var_0', 21, 0),
      (store_relation, ':var_1', ':var_0', '$g_talk_troop_faction'),
      (neg|ge, ':var_1', 0),
      (str_store_faction_name, 1, ':var_0'),
    ], 'Tell me more about the war with {s1}.', 'lord_talk_ask_about_war_details', [
      (store_repeat_object, '$faction_requested_to_learn_more_details_about_the_war_against'),
    ]],

  [anyone|plyr, 'lord_talk_ask_about_war_2', [], "That's all I wanted to know. Thank you.", 'lord_pretalk', []],

  [anyone, 'lord_talk_ask_about_war_details', [], 'We have {reg5?{reg5}:no} {reg3?armies:army} and they have {reg6?{reg6}:none}. Overall, {s9}.', 'lord_talk_ask_about_war_2', [
      (call_script, 'script_faction_get_number_of_armies', '$g_encountered_party_faction'),
      (assign, reg5, reg0),
      (assign, reg3, 1),
      (try_begin),
        (eq, reg5, 1),
        (assign, reg3, 0),
      (try_end),
      (call_script, 'script_faction_get_number_of_armies', '$faction_requested_to_learn_more_details_about_the_war_against'),
      (assign, reg6, reg0),
      (assign, reg4, 1),
      (try_begin),
        (eq, reg6, 1),
        (assign, reg4, 0),
      (try_end),
      (store_div, ':var_0', reg5, 2),
      (store_div, ':var_1', reg6, 2),
      (store_sub, ':var_2', ':var_0', ':var_1'),
      (val_clamp, ':var_2', -4, 5),
      (val_add, ':var_2', 4),
      (store_add, ':var_3', 'str_war_report_minus_4', ':var_2'),
      (str_store_string, 9, ':var_3'),
    ]],

  [anyone|plyr, 'lord_talk', [
      (eq, '$talk_context', 2),
      (neg|ge, '$g_encountered_party_relation', 0),
      (str_store_troop_name, 4, '$g_talk_troop'),
    ], 'I say this only once, {s4}! Surrender or die!', 'party_encounter_lord_hostile_ultimatum_surrender', []],

  [anyone, 'party_encounter_lord_hostile_ultimatum_surrender', [], '{s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_lord_challenged_default'),
      (call_script, 'script_make_kingdom_hostile_to_player', '$g_encountered_party_faction', -3),
      (try_begin),
        (gt, '$g_talk_troop_relation', -10),
        (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
      (try_end),
      (assign, '$encountered_party_hostile', 1),
    ]],

  [anyone|plyr, 'lord_talk', [
      (eq, '$talk_context', 2),
      (neg|eq, '$g_encountered_party_faction', '$players_kingdom'),
      (ge, '$g_encountered_party_relation', 0),
    ], "I'm here to deliver you my demands!", 'lord_predemand', []],

  [anyone, 'lord_predemand', [], 'Eh? What do you want?', 'lord_demand', []],

  [anyone|plyr, 'lord_demand', [
      (neg|eq, '$g_encountered_party_faction', '$players_kingdom'),
      (ge, '$g_encountered_party_relation', 0),
    ], 'I offer you one chance to surrender or die.', 'lord_ultimatum_surrender', []],

  [anyone, 'lord_ultimatum_surrender', [
      (ge, '$g_encountered_party_relation', 0),
    ], '{s43}', 'lord_attack_verify', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_unprovoked_attack_default'),
    ]],

  [anyone|plyr, 'lord_attack_verify', [], "Forgive me sir. I don't know what I was thinking.", 'lord_attack_verify_cancel', []],

  [anyone, 'lord_attack_verify_cancel', [], 'Be gone, then.', 'close_window', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'lord_attack_verify', [], 'That is none of your business. Prepare to fight!', 'lord_attack_verify_commit', []],

  [anyone, 'lord_ultimatum_surrender', [], '{s43}', 'lord_attack_verify_b', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_unnecessary_attack_default'),
      (call_script, 'script_make_kingdom_hostile_to_player', '$g_encountered_party_faction', -3),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -5),
    ]],

  [anyone|plyr, 'lord_attack_verify_b', [], "Forgive me sir. I don't know what I was thinking.", 'lord_attack_verify_cancel', []],

  [anyone|plyr, 'lord_attack_verify_b', [], 'I stand my ground. Prepare to fight!', 'lord_attack_verify_commit', []],

  [anyone, 'lord_attack_verify_commit', [], '{s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_lord_challenged_default'),
      (call_script, 'script_make_kingdom_hostile_to_player', '$g_encountered_party_faction', -3),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -30),
    ]],

  [anyone|plyr, 'lord_demand', [], "Forgive me. It's nothing.", 'lord_pretalk', []],

  [anyone|plyr, 'lord_talk', [
      (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (troop_slot_eq, '$g_talk_troop', 140, 0),
      (assign, ':var_0', 0),
      (try_for_range, ':var_1', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
        (troop_slot_eq, ':var_1', 14, '$g_talk_troop_faction'),
        (assign, ':var_0', ':var_1'),
      (try_end),
      (troop_slot_ge, ':var_0', 5, 1),
      (str_store_troop_name, 45, ':var_0'),
      (troop_get_type, reg3, ':var_0'),
    ], 'I have met in my travels one who calls {reg3?herself:himself} {s45}...', 'liege_defends_claim_1', []],

  [anyone, 'liege_defends_claim_1', [], 'Oh really? It is not everyone who dares mention that name in my presence. I am not sure whether to reward your bravery, or punish you for your impudence.', 'liege_defends_claim_2', [
      (troop_set_slot, '$g_talk_troop', 140, 1),
    ]],

  [anyone, 'liege_defends_claim_2', [], 'Very well. I will indulge your curiosity. But listen closely, because I do not wish to speak of this matter again.', 'liege_defends_claim_3', []],

  [anyone, 'liege_defends_claim_3', [], '{s48}', 'liege_defends_claim_4', [
      (store_sub, ':var_0', '$g_talk_troop_faction', 'fac_kingdom_1'),
      (val_add, ':var_0', 'str_swadian_rebellion_monarch_response_1'),
      (str_store_string, 48, ':var_0'),
    ]],

  [anyone, 'liege_defends_claim_4', [], '{s48}', 'lord_talk', [
      (store_sub, ':var_0', '$g_talk_troop_faction', 'fac_kingdom_1'),
      (val_add, ':var_0', 'str_swadian_rebellion_monarch_response_2'),
      (str_store_string, 48, ':var_0'),
    ]],

  [anyone|plyr, 'lord_talk', [
      (gt, '$supported_pretender', 0),
      (eq, '$supported_pretender_old_faction', '$g_talk_troop_faction'),
      (troop_slot_eq, '$g_talk_troop', 140, 0),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (troop_slot_ge, '$g_talk_troop', 10, 1),
      (str_store_troop_name, 12, '$supported_pretender'),
      (str_store_faction_name, 14, '$supported_pretender_old_faction'),
      (faction_get_slot, ':var_0', '$supported_pretender_old_faction', 10),
      (str_store_troop_name, 15, ':var_0'),
    ], '{s12} is the rightful ruler of {s14}. Join our cause against the usurper, {s15}!', 'lord_join_rebellion_suggest', []],

  [anyone|plyr, 'lord_talk', [
      (eq, '$cheat_mode', 1),
      (gt, '$supported_pretender', 0),
      (eq, '$supported_pretender_old_faction', '$g_talk_troop_faction'),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (troop_slot_ge, '$g_talk_troop', 10, 1),
    ], 'CHEAT: Join our cause by force.', 'lord_join_rebellion_suggest_cheat', []],

  [anyone|plyr, 'party_encounter_lord_hostile_attacker_2', [
      (eq, '$cheat_mode', 1),
      (gt, '$supported_pretender', 0),
      (eq, '$supported_pretender_old_faction', '$g_talk_troop_faction'),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (troop_slot_ge, '$g_talk_troop', 10, 1),
    ], 'CHEAT: Join our cause by force.', 'lord_join_rebellion_suggest_cheat', []],

  [anyone, 'lord_join_rebellion_suggest_cheat', [], 'Cheat:Allright.', 'lord_join_rebellion_ask_for_order', [
      (troop_set_slot, '$g_talk_troop', 140, 1),
      (call_script, 'script_change_troop_faction', '$g_talk_troop', '$players_kingdom'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'party_encounter_lord_hostile_attacker_2', [
      (gt, '$supported_pretender', 0),
      (eq, '$supported_pretender_old_faction', '$g_talk_troop_faction'),
      (troop_slot_eq, '$g_talk_troop', 140, 0),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (troop_slot_ge, '$g_talk_troop', 10, 1),
      (str_store_troop_name, 12, '$supported_pretender'),
      (str_store_faction_name, 14, '$supported_pretender_old_faction'),
      (faction_get_slot, ':var_0', '$supported_pretender_old_faction', 10),
      (str_store_troop_name, 15, ':var_0'),
    ], '{s12} is your rightful ruler. Join our cause against the usurper, {s15}!', 'lord_join_rebellion_suggest', []],

  [anyone, 'lord_join_rebellion_suggest', [
      (eq, '$talk_context', 2),
      (encountered_party_is_attacker),
      (neg|ge, '$g_talk_troop_relation', -5),
    ], 'I have no time to bandy words with the likes of you. Now defend yourself!', 'party_encounter_lord_hostile_attacker_2', [
      (troop_set_slot, '$g_talk_troop', 140, 1),
    ]],

  [anyone, 'lord_join_rebellion_suggest', [
      (neg|ge, '$g_talk_troop_relation', -10),
    ], 'I have no time to bandy words with the likes of you.', 'lord_start', [
      (troop_set_slot, '$g_talk_troop', 140, 1),
    ]],

  [anyone, 'lord_join_rebellion_suggest', [
      (assign, '$g_rebellion_suggest_friends_stronger', 0),
      (call_script, 'script_init_ai_calculation'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (gt, ':var_0', 0),
      (party_get_slot, ':var_1', ':var_0', 57),
      (party_get_slot, ':var_2', ':var_0', 58),
      (party_get_slot, ':var_3', ':var_0', 56),
      (val_sub, ':var_1', ':var_3'),
      (val_add, ':var_2', ':var_3'),
      (gt, ':var_1', ':var_2'),
      (assign, '$g_rebellion_suggest_friends_stronger', 1),
      (encountered_party_is_attacker),
    ], '{s43}', 'party_encounter_lord_hostile_attacker_2', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_talk_later_default'),
    ]],

  [anyone, 'lord_join_rebellion_suggest', [
      (eq, '$g_rebellion_suggest_friends_stronger', 1),
    ], '{s43}', 'lord_start', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_talk_later_default'),
    ]],

  [anyone, 'lord_join_rebellion_suggest', [], '{s43}', 'lord_join_rebellion_suggest_1b', [
      (troop_set_slot, '$g_talk_troop', 140, 1),
      (faction_get_slot, ':var_0', '$players_kingdom', 10),
      (troop_get_type, reg3, ':var_0'),
      (faction_get_slot, ':var_1', '$g_talk_troop_faction', 10),
      (str_store_troop_name, 45, ':var_0'),
      (str_store_troop_name, 46, ':var_1'),
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_rebellion_dilemma_default'),
      (call_script, 'script_find_rival_from_faction', '$g_talk_troop', '$players_kingdom'),
      (assign, '$rival_lord', reg0),
      (assign, '$rebellion_chance', 40),
      (assign, '$prior_argument_value', 0),
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 1),
      (store_mul, ':var_2', reg0, '$player_made_legitimacy_claim'),
      (val_add, '$prior_argument_value', ':var_2'),
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 2),
      (store_mul, ':var_2', reg0, '$player_made_ruler_claim'),
      (val_add, '$prior_argument_value', ':var_2'),
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 4),
      (store_mul, ':var_2', reg0, '$player_made_strength_claim'),
      (val_add, '$prior_argument_value', ':var_2'),
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 3),
      (store_mul, ':var_2', reg0, '$player_made_benefit_claim'),
      (val_add, '$prior_argument_value', ':var_2'),
      (val_div, '$prior_argument_value', 5),
    ]],

  [anyone, 'lord_join_rebellion_suggest_1b', [], '{s43}', 'lord_join_rebellion_suggest_2', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_rebellion_dilemma_2_default'),
    ]],

  [anyone, 'lord_join_rebellion_suggest_2', [
      (neg|eq, '$prior_argument_value', 0),
    ], '{s47}', 'lord_join_rebellion_suggest_2', [
      (try_begin),
        (gt, '$prior_argument_value', 10),
        (str_store_string, 47, 'str_rebellion_prior_argument_very_favorable'),
        (str_store_string, 49, 'str_but_comma_3'),
      (else_try),
        (gt, '$prior_argument_value', 0),
        (str_store_string, 47, 'str_rebellion_prior_argument_favorable'),
        (str_store_string, 49, 'str_but_comma_3'),
      (else_try),
        (is_between, '$prior_argument_value', -10, 0),
        (str_store_string, 47, 'str_rebellion_prior_argument_unfavorable'),
        (str_store_string, 49, 'str_and_comma_3'),
      (else_try),
        (neg|ge, '$prior_argument_value', -10),
        (str_store_string, 47, 'str_rebellion_prior_argument_very_unfavorable'),
        (str_store_string, 49, 'str_and_comma_3'),
      (try_end),
      (val_add, '$rebellion_chance', '$prior_argument_value'),
      (assign, reg6, '$prior_argument_value'),
      (assign, '$prior_argument_value', 0),
      (assign, reg7, '$rebellion_chance'),
      (display_message, '@Prior argument effect: {reg6}, rebellion chance: {reg7}'),
    ]],

  [anyone, 'lord_join_rebellion_suggest_2', [
      (gt, '$rival_lord', 0),
    ], '{s43}', 'lord_join_rebellion_suggest_2', [
      (str_store_troop_name, 44, '$rival_lord'),
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_rebellion_rival_default'),
      (assign, '$rival_lord', 0),
      (val_sub, '$rebellion_chance', 30),
      (assign, reg7, '$rebellion_chance'),
      (display_message, '@Rebellion chance -30 from rival = {reg7}'),
    ]],

  [anyone, 'lord_join_rebellion_suggest_2', [], 'So tell me. Why should I support {s45}?', 'lord_join_rebellion_suggest_3', []],

  [anyone|plyr, 'lord_join_rebellion_suggest_3', [
      (troop_get_type, reg39, '$g_talk_troop'),
    ], 'Legality -- {s45} has the better claim to the throne', 'lord_join_rebellion_suggest_4', [
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 1),
      (val_add, '$player_made_legitimacy_claim', 1),
      (assign, '$current_argument', 1),
      (assign, '$current_argument_value', reg0),
    ]],

  [anyone|plyr, 'lord_join_rebellion_suggest_3', [
      (troop_get_type, reg39, '$g_talk_troop'),
    ], 'Justice -- {s45} will treat {reg39?her:his} subjects better than {s46}', 'lord_join_rebellion_suggest_4', [
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 2),
      (val_add, '$player_made_ruler_claim', 1),
      (assign, '$current_argument', 2),
      (assign, '$current_argument_value', reg0),
    ]],

  [anyone|plyr, 'lord_join_rebellion_suggest_3', [
      (troop_get_type, reg39, '$g_talk_troop'),
    ], 'Expediency -- {s45} will win, and the sooner  {reg39?she:he} wins, the sooner this war will end.', 'lord_join_rebellion_suggest_4', [
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 4),
      (val_add, '$player_made_strength_claim', 1),
      (assign, '$current_argument', 4),
      (assign, '$current_argument_value', reg0),
    ]],

  [anyone|plyr, 'lord_join_rebellion_suggest_3', [
      (troop_get_type, reg39, '$g_talk_troop'),
    ], 'Self-interest -- {s45} will reward  {reg39?her:his} followers well.', 'lord_join_rebellion_suggest_4', [
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 3),
      (val_add, '$player_made_benefit_claim', 1),
      (assign, '$current_argument', 3),
      (assign, '$current_argument_value', reg0),
    ]],

  [anyone|plyr, 'lord_join_rebellion_suggest_3', [], 'None of the usual reasons. My thinking is a little different.', 'lord_join_rebellion_suggest_4', [
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 0),
      (assign, '$current_argument', 0),
      (assign, '$current_argument_value', 0),
    ]],

  [anyone|plyr, 'lord_join_rebellion_suggest_3', [], 'There is more than one reason. I will let you make up your own mind.', 'lord_join_rebellion_suggest_4', [
      (call_script, 'script_rebellion_arguments', '$g_talk_troop', 0),
      (assign, '$current_argument', 0),
      (assign, '$current_argument_value', 0),
    ]],

  [anyone|plyr, 'lord_join_rebellion_suggest_3', [], 'If that is your reasoning, perhaps you should remain loyal to {s46}.', 'lord_join_rebellion_suggest_5', [
      (assign, '$rebellion_check', 1),
      (assign, '$rebellion_chance', 0),
    ]],

  [anyone, 'lord_join_rebellion_suggest_4', [
      (neg|eq, '$current_argument', 0),
      (gt, '$current_argument_value', 0),
      (assign, ':var_0', 0),
      (assign, ':var_1', 0),
      (try_begin),
        (gt, '$player_made_benefit_claim', 0),
        (val_add, ':var_0', 1),
        (assign, ':var_1', 3),
      (try_end),
      (try_begin),
        (gt, '$player_made_strength_claim', 0),
        (val_add, ':var_0', 1),
        (try_begin),
          (gt, '$player_made_strength_claim', '$player_made_benefit_claim'),
          (assign, ':var_1', 4),
        (try_end),
      (try_end),
      (try_begin),
        (gt, '$player_made_ruler_claim', 0),
        (val_add, ':var_0', 1),
        (try_begin),
          (gt, '$player_made_ruler_claim', '$player_made_strength_claim'),
          (gt, '$player_made_ruler_claim', '$player_made_benefit_claim'),
          (assign, ':var_1', 2),
        (try_end),
      (try_end),
      (try_begin),
        (gt, '$player_made_benefit_claim', 0),
        (val_add, ':var_0', 1),
        (try_begin),
          (gt, '$player_made_legitimacy_claim', '$player_made_ruler_claim'),
          (gt, '$player_made_legitimacy_claim', '$player_made_strength_claim'),
          (gt, '$player_made_legitimacy_claim', '$player_made_benefit_claim'),
          (assign, ':var_1', 1),
        (try_end),
      (try_end),
      (neg|eq, '$current_argument', ':var_1'),
      (store_random_in_range, ':var_2', 1, 5),
      (assign, reg10, ':var_2'),
      (assign, reg11, ':var_0'),
      (display_message, '@Consistency check: {reg10}/{reg11}'),
      (neg|ge, ':var_2', ':var_0'),
    ], 'Hmm. Do you perhaps tell each lord something different, depending on what you think he most wants to hear?', 'lord_join_rebellion_suggest_4', [
      (assign, '$current_argument_value', -5),
    ]],

  [anyone, 'lord_join_rebellion_suggest_4', [], 'Very well. {s51}{s52}{s53}{s54}{s55}', 'lord_join_rebellion_suggest_5', [
      (try_for_range, ':var_0', 51, 60),
        (str_clear, ':var_0'),
      (try_end),
      (try_begin),
        (neg|eq, '$current_argument', 0),
        (try_begin),
          (gt, '$current_argument_value', 0),
          (str_store_string, 51, 'str_rebellion_argument_favorable'),
        (else_try),
          (eq, '$current_argument_value', 0),
          (str_store_string, 51, 'str_rebellion_argument_neutral'),
        (else_try),
          (neg|ge, '$current_argument_value', 0),
          (str_store_string, 51, 'str_rebellion_argument_unfavorable'),
        (try_end),
        (val_add, '$rebellion_chance', '$current_argument_value'),
        (assign, reg6, '$current_argument_value'),
        (assign, reg7, '$rebellion_chance'),
        (display_message, '@Current argument effect: {reg6}, rebellion chance: {reg7}'),
        (store_skill_level, ':var_1', 'skl_persuasion', 'trp_player'),
        (val_mul, ':var_1', 5),
        (store_random_in_range, ':var_2', -10, ':var_1'),
        (store_add, ':var_3', ':var_2', '$current_argument_value'),
        (str_store_string, 52, 'str_and_comma_1'),
        (try_begin),
          (gt, ':var_2', 10),
          (str_store_string, 53, 'str_rebellion_persuasion_favorable'),
          (try_begin),
            (neg|ge, '$current_argument_value', 0),
            (str_store_string, 52, 'str_but_comma_1'),
          (try_end),
        (else_try),
          (neg|ge, ':var_3', 0),
          (neg|ge, ':var_2', 0),
          (str_store_string, 53, 'str_rebellion_persuasion_unfavorable'),
          (try_begin),
            (ge, '$current_argument_value', 0),
            (str_store_string, 52, 'str_but_comma_1'),
          (try_end),
        (else_try),
          (str_store_string, 53, 'str_rebellion_persuasion_neutral'),
          (try_begin),
            (neg|ge, '$current_argument_value', 0),
            (str_store_string, 52, 'str_but_comma_1'),
          (try_end),
        (try_end),
        (val_add, '$rebellion_chance', ':var_2'),
        (assign, reg6, ':var_2'),
        (assign, reg7, '$rebellion_chance'),
        (display_message, '@Persuasion effect: {reg6}, rebellion chance: {reg7}'),
        (str_store_string, 54, 'str_and_comma_2'),
        (try_begin),
          (gt, ':var_3', 0),
          (neg|ge, '$g_talk_troop_relation', 5),
          (str_store_string, 54, 'str_but_comma_2'),
        (else_try),
          (neg|gt, ':var_3', 0),
          (ge, '$g_talk_troop_relation', 5),
          (str_store_string, 54, 'str_but_comma_2'),
        (try_end),
      (try_end),
      (try_begin),
        (gt, '$g_talk_troop_relation', 20),
        (str_store_string, 55, 'str_rebellion_relation_very_favorable'),
      (else_try),
        (gt, '$g_talk_troop_relation', 5),
        (str_store_string, 55, 'str_rebellion_relation_favorable'),
      (else_try),
        (gt, '$g_talk_troop_relation', -5),
        (str_store_string, 55, 'str_rebellion_relation_neutral'),
      (else_try),
        (str_store_string, 55, 'str_rebellion_relation_unfavorable'),
      (try_end),
      (val_add, '$rebellion_chance', '$g_talk_troop_relation'),
      (assign, reg6, '$g_talk_troop_relation'),
      (assign, reg7, '$rebellion_chance'),
      (display_message, '@Personal relation effect: {reg6}, rebellion chance: {reg7}'),
      (store_random_in_range, '$rebellion_check', 0, 100),
      (assign, reg6, '$rebellion_check'),
      (display_message, '@Rebellion check: {reg6}'),
    ]],

  [anyone, 'lord_join_rebellion_suggest_5', [
      (neg|ge, '$rebellion_check', '$rebellion_chance'),
    ], '{s43}', 'lord_join_rebellion_ask_for_order', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_rebellion_agree_default'),
      (troop_set_slot, '$g_talk_troop', 140, 1),
      (call_script, 'script_change_troop_faction', '$g_talk_troop', '$players_kingdom'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (party_set_faction, ':var_0', '$players_kingdom'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_join_rebellion_suggest_5', [
      (encountered_party_is_attacker),
    ], '{s43}', 'party_encounter_lord_hostile_attacker_2', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_rebellion_refuse_default'),
    ]],

  [anyone, 'lord_join_rebellion_suggest_5', [], '{s43}', 'lord_talk', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_rebellion_refuse_default'),
    ]],

  [anyone, 'lord_join_rebellion_ask_for_order', [], "All right. So, what's the plan? What do you want me to do?", 'lord_give_order', []],

  [anyone|plyr, 'lord_talk', [
      (eq, '$cheat_mode', 1),
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
    ], 'CHEAT:I want to suggest a course of action.', 'lord_suggest_action_ask', []],

  [anyone, 'lord_tell_objective', [
      (troop_slot_ge, '$g_talk_troop', 8, 0),
    ], "What am I doing? What does it look like I'm doing?! I'm a prisoner here!", 'lord_pretalk', []],

  [anyone, 'lord_tell_objective', [
      (troop_slot_eq, '$g_talk_troop', 10, -1),
    ], 'I am not commanding any men at the moment.', 'lord_pretalk', []],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 7),
      (party_get_attached_to, ':var_0', '$g_talk_troop_party'),
      (try_begin),
        (neg|ge, ':var_0', 0),
        (party_get_cur_town, ':var_0', '$g_talk_troop_party'),
      (try_end),
      (is_between, ':var_0', 'p_town_1', 'p_salt_mine'),
    ], 'We are resting at {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 7),
    ], 'We are travelling to {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 16),
    ], 'We are recruiting new soldiers from {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 4),
    ], 'We are scouting for the enemy around {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 5),
    ], 'We are laying waste to the village of {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 14),
    ], 'We are retreating to {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 1),
    ], 'We are besieging {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 10),
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (party_is_active, ':var_0'),
    ], 'We are fighting against {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (party_slot_eq, '$g_talk_troop_party', 4, 11),
    ], 'We are accompanying {s1}.', 'lord_pretalk', [
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'lord_tell_objective', [
      (assign, ':var_0', 0),
      (try_begin),
        (party_slot_eq, '$g_talk_troop_party', 4, -1),
        (assign, ':var_0', 1),
      (else_try),
        (party_slot_eq, '$g_talk_troop_party', 4, 10),
        (party_get_slot, ':var_1', '$g_talk_troop_party', 5),
        (neg|party_is_active, ':var_1'),
        (assign, ':var_0', 1),
      (try_end),
      (eq, ':var_0', 1),
    ], 'We are reconsidering our next objective.', 'lord_pretalk', []],

  [anyone, 'lord_tell_objective', [], "I don't know: {reg1} {s1}", 'lord_pretalk', [
      (party_get_slot, reg1, '$g_talk_troop_party', 4),
      (party_get_slot, ':var_0', '$g_talk_troop_party', 5),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone|plyr, 'lord_talk', [
      (eq, '$talk_context', 2),
      (eq, '$g_talk_troop_faction', '$players_kingdom'),
      (party_slot_eq, '$g_encountered_party', 31, 0),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 7, 'trp_player'),
    ], 'Will you follow me? I have a plan.', 'lord_ask_follow', []],

  [anyone, 'lord_ask_follow', [
      (party_get_slot, ':var_0', '$g_encountered_party', 33),
      (store_current_hours, ':var_1'),
      (neg|ge, ':var_1', ':var_0'),
    ], 'I enjoy your company, {playername}, but there are other things I must attend to. Perhaps in a few days I can ride with you again.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_ask_follow', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 7),
      (troop_get_slot, ':var_1', 'trp_player', 7),
      (val_mul, ':var_0', 3),
      (val_div, ':var_0', 4),
      (neg|ge, ':var_1', ':var_0'),
    ], "That would hardly be proper, {playername}. Why don't you follow me instead?", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_ask_follow', [
      (neg|ge, '$g_talk_troop_relation', 25),
    ], '{s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_lord_follow_refusal_default'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_ask_follow', [], 'Lead the way, {playername}! Let us bring death and defeat to all our enemies.', 'close_window', [
      (party_set_slot, '$g_talk_troop_party', 30, 'p_main_party'),
      (call_script, 'script_party_decide_next_ai_state_under_command', '$g_talk_troop_party'),
      (store_current_hours, ':var_0'),
      (store_add, ':var_1', 30, '$g_talk_troop_relation'),
      (val_div, ':var_1', 2),
      (val_add, ':var_0', ':var_1'),
      (party_set_slot, '$g_encountered_party', 32, ':var_0'),
      (party_set_slot, '$g_encountered_party', 31, 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_talk_preoffer', [], 'Yes?', 'lord_talk_offer', []],

  [anyone|plyr, 'lord_talk_offer', [
      (eq, 1, 0),
    ], 'I wish to ransom one of your prisoners.', 'knight_offer_join', []],

  [anyone|plyr, 'lord_talk_offer', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'knight_offer_join', [
      (call_script, 'script_cf_is_quest_troop', '$g_talk_troop'),
    ], "I fear I cannot join you at the moment, {playername}, I've important business to attend to and it cannot wait.", 'hero_pretalk', []],

  [anyone, 'knight_offer_join', [
      (neg|ge, '$g_talk_troop_relation', 5),
      (store_character_level, ':var_0', 'trp_player'),
      (store_character_level, ':var_1', '$g_talk_troop'),
      (val_mul, ':var_0', 2),
      (neg|ge, ':var_0', ':var_1'),
    ], 'You forget your place, {sir/madam}. I do not take orders from the likes of you.', 'hero_pretalk', []],

  [anyone, 'knight_offer_join', [
      (assign, ':var_0', 0),
      (try_for_range, ':var_1', 'trp_kingdom_1_lord', 'trp_heroes_end'),
        (troop_slot_eq, ':var_1', 2, 3),
        (val_add, ':var_0', 1),
      (try_end),
      (assign, reg5, ':var_0'),
      (store_add, reg6, reg5, 1),
      (val_mul, reg6, reg6),
      (val_mul, reg6, 1000),
      (gt, reg6, 0),
    ], "I would be glad to fight at your side, my friend, but there is a problem... The thing is, I've found myself in a bit of debt that I must repay very soon. {reg6} yen altogether, and I am honour-bound to return every coin. Unless you've got {reg6} yen with you that you can spare, I've to keep my mind on getting this weight off my neck.", 'knight_offer_join_2', []],

  [anyone, 'knight_offer_join', [
      (gt, reg6, 100000),
    ], 'Join you? I think not.', 'close_window', []],

  [anyone, 'knight_offer_join', [], "Aye, my friend, I'll be happy to join you.", 'knight_offer_join_2', []],

  [anyone|plyr, 'knight_offer_join_2', [
      (gt, reg6, 0),
      (store_troop_gold, ':var_0', 'trp_player'),
      (gt, ':var_0', reg6),
    ], "Here, take it, all {reg6} yen you need. 'Tis only money.", 'knight_offer_join_accept', [
      (troop_remove_gold, 'trp_player', reg6),
    ]],

  [anyone|plyr, 'knight_offer_join_2', [
      (neg|gt, reg6, 0),
    ], 'Then let us ride together, my friend.', 'knight_offer_join_accept', []],

  [anyone|plyr, 'knight_offer_join_2', [
      (eq, '$talk_context', 8),
    ], "That's good to know. I will think on it.", 'close_window', []],

  [anyone|plyr, 'knight_offer_join_2', [
      (neg|eq, '$talk_context', 8),
    ], "That's good to know. I will think on it.", 'hero_pretalk', []],

  [anyone, 'knight_offer_join_accept', [
      (troop_slot_ge, '$g_talk_troop', 10, 1),
    ], "I've some trusted men in my band who could be of use to you. What do you wish to do with them?", 'knight_offer_join_accept_party', []],

  [anyone, 'knight_offer_join_accept', [], 'Ah, certainly, it might be fun!', 'close_window', [
      (call_script, 'script_recruit_troop_as_companion', '$g_talk_troop'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'knight_offer_join_accept_party', [], "You may disband your men. I've no need for other troops.", 'knight_join_party_disband', []],

  [anyone|plyr, 'knight_offer_join_accept_party', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (party_can_join_party, ':var_0', 'p_main_party'),
    ], 'Your men may join as well. We need every soldier we can muster.', 'knight_join_party_join', []],

  [anyone|plyr, 'knight_offer_join_accept_party', [
      (is_between, '$g_encountered_party', 'p_town_1', 'p_salt_mine'),
    ], 'Lead your men out of the town. I shall catch up with you on the road.', 'knight_join_party_lead_out', []],

  [anyone|plyr, 'knight_offer_join_accept_party', [
      (neg|is_between, '$g_encountered_party', 'p_town_1', 'p_salt_mine'),
    ], "Keep doing what you were doing. I'll catch up with you later.", 'knight_join_party_lead_out', []],

  [anyone, 'knight_join_party_disband', [], "Ah . . . Very well, {playername}. Much as I dislike losing good men, the decision is yours. I'll disband my troops and join you.", 'close_window', [
      (call_script, 'script_recruit_troop_as_companion', '$g_talk_troop'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (party_detach, ':var_0'),
      (remove_party, ':var_0'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'knight_join_party_join', [], 'Excellent. My lads and I will ride with you.', 'close_window', [
      (call_script, 'script_recruit_troop_as_companion', '$g_talk_troop'),
      (party_remove_members, 'p_main_party', '$g_talk_troop', 1),
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (assign, '$g_move_heroes', 1),
      (call_script, 'script_party_add_party', 'p_main_party', ':var_0'),
      (party_detach, ':var_0'),
      (remove_party, ':var_0'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'knight_join_party_lead_out', [], 'Very well then. I shall maintain a patrol of this area. Return if you have further orders for me.', 'close_window', [
      (call_script, 'script_recruit_troop_as_companion', '$g_talk_troop'),
      (party_remove_members, 'p_main_party', '$g_talk_troop', 1),
      (troop_get_slot, ':var_0', '$g_talk_troop', 10),
      (party_set_faction, ':var_0', 'fac_player_supporters_faction'),
      (party_detach, ':var_0'),
      (party_set_ai_behavior, ':var_0', 2),
      (party_set_flags, ':var_0', 65536, 0),
    ]],

  [anyone, 'lord_enter_service_reject', [], 'What pigswill! And to think I would offer you a place among my nobles. Begone, beggar, before I lose my temper!', 'close_window', [
      (try_begin),
        (store_partner_quest, ':var_0'),
        (eq, ':var_0', 'qst_join_faction'),
        (call_script, 'script_abort_quest', 'qst_join_faction', 1),
      (try_end),
      (assign, '$g_invite_faction', 0),
      (assign, '$g_invite_faction_lord', 0),
      (assign, '$g_invite_offered_center', 0),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_ask_enter_service', [
      (gt, '$players_kingdom', 0),
      (neg|eq, '$players_kingdom', '$g_talk_troop_faction'),
      (faction_get_slot, ':var_0', '$players_kingdom', 10),
      (neg|eq, ':var_0', 'trp_player'),
      (str_store_troop_name, 5, ':var_0'),
    ], 'You are already oath-bound to serve {s5}, are you not?', 'lord_give_oath_under_oath_already', []],

  [anyone|plyr, 'lord_give_oath_under_oath_already', [], 'Indeed I am, {s65}. Forgive my rambling.', 'lord_pretalk', []],

  [anyone, 'lord_ask_enter_service', [
      (neg|ge, '$g_talk_troop_relation', -5),
    ], 'I accept oaths only from those I can trust to keep them, {playername}.', 'lord_pretalk', []],

  [anyone, 'lord_ask_enter_service', [
      (assign, '$g_invite_offered_center', -1),
      (troop_get_slot, ':var_0', 'trp_player', 7),
      (store_mul, ':var_1', '$g_talk_troop_relation', 5),
      (val_add, ':var_1', ':var_0'),
      (call_script, 'script_get_number_of_hero_centers', 'trp_player'),
      (assign, ':var_2', reg0),
      (store_mul, ':var_3', ':var_2', 50),
      (val_add, ':var_1', ':var_3'),
      (ge, ':var_1', 150),
      (try_begin),
        (eq, ':var_2', 0),
        (call_script, 'script_get_poorest_village_of_faction', '$g_talk_troop_faction'),
        (gt, reg0, 0),
        (assign, '$g_invite_offered_center', reg0),
      (try_end),
    ], 'You are known as a brave {man-at-arms/warrior} and a fine leader of men, {playername}. I shall be pleased to accept your sword into my service and bestow vassalage upon you, if you are ready to swear homage to me.', 'lord_give_oath_1', []],

  [anyone, 'lord_ask_enter_service', [], "You've yet to show yourself as a competent commander, {playername}. Take your sword to my enemies and prove to me that you are worthy of becoming my vassal. Then we may speak more of this.", 'lord_pretalk', []],

  [anyone|plyr, 'lord_give_oath_1', [], 'I am ready, {s65}.', 'lord_give_oath_2', []],

  [anyone|plyr, 'lord_give_oath_1', [], 'Forgive me, {s65}, I must give the matter more thought first...', 'lord_give_oath_give_up', []],

  [anyone, 'lord_give_oath_give_up', [], 'What are you playing at, {playername}? Go and make up your mind, and stop wasting my time.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_give_oath_2', [], 'Good. Then repeat the words of the oath with me: I WILL...', 'lord_give_oath_3', [
      (str_store_faction_name, 41, '$g_talk_troop_faction'),
      (try_begin),
        (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
        (troop_get_slot, ':var_0', '$g_talk_troop', 14),
        (str_store_faction_name, 41, ':var_0'),
      (try_end),
    ]],

  [anyone|plyr, 'lord_give_oath_3', [], 'I WILL...', 'lord_give_oath_4', []],

  [anyone|plyr, 'lord_give_oath_3', [], 'Excuse me, {reg65?my lady:sir}. But I feel I need to think about this.', 'lord_give_oath_give_up', []],

  [anyone, 'lord_give_oath_4', [], '...BE...', 'lord_give_oath_5', []],

  [anyone|plyr, 'lord_give_oath_5', [], 'BE...', 'lord_give_oath_6', []],

  [anyone|plyr, 'lord_give_oath_5', [], '{reg65?My lady:Sir}, may I ask for some time to think about this?', 'lord_give_oath_give_up', []],

  [anyone, 'lord_give_oath_6', [], '...YOUR...', 'lord_give_oath_7', []],

  [anyone|plyr, 'lord_give_oath_7', [], '...YOUR...', 'lord_give_oath_8', []],

  [anyone|plyr, 'lord_give_oath_7', [], '{reg65?My lady:My lord}, please give me more time to think about this.', 'lord_give_oath_give_up', []],

  [anyone, 'lord_give_oath_8', [], '...BOYFRIEND...', 'lord_give_oath_9', []],

  [anyone|plyr, 'lord_give_oath_9', [], '...Eh?  Whit the fuck?!..', 'lord_give_oath_10', []],

  [anyone|plyr, 'lord_give_oath_9', [], '{reg65?My lady:Sir}, I must have more time to consider this.', 'lord_give_oath_give_up', []],

  [anyone, 'lord_give_oath_10', [], "Haha, only joking, {playername}. Just testin' you. ...But, you know, if you're ever lonely or anything...", 'lord_give_oath_go_on_2', []],

  [anyone, 'lord_give_oath_go_on_2', [
      (assign, reg1, 1),
      (try_begin),
        (neg|gt, '$g_invite_offered_center', 0),
        (assign, reg1, 0),
      (else_try),
        (str_store_party_name, 1, '$g_invite_offered_center'),
      (try_end),
    ], "Ahem...  Anyway. You're my wife now. I will give you my protection.{reg1? And I give you the title deeds of {s1} with all its rents and revenues.:}", 'lord_give_oath_go_on_3', []],

  [anyone, 'lord_give_oath_go_on_3', [], 'You have done a wise thing, {playername}. Serve me well and I promise, you will rise high.', 'lord_give_conclude', []],

  [anyone|plyr, 'lord_give_conclude', [
      (troop_get_type, reg39, '$g_talk_troop'),
    ], 'I thank you, {reg39?my lady:lord}.', 'lord_give_conclude_2', [
      (try_begin),
        (is_between, '$g_talk_troop', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
        (assign, '$supported_pretender', '$g_talk_troop'),
        (troop_get_slot, '$supported_pretender_old_faction', '$g_talk_troop', 14),
        (troop_set_faction, '$g_talk_troop', 'fac_player_supporters_faction'),
        (faction_set_slot, 'fac_player_supporters_faction', 10, '$g_talk_troop'),
        (assign, '$g_talk_troop_faction', 'fac_player_supporters_faction'),
        (quest_set_slot, 'qst_rebel_against_kingdom', 6, '$g_talk_troop'),
        (quest_set_slot, 'qst_rebel_against_kingdom', 3, '$supported_pretender_old_faction'),
        (str_store_faction_name_link, 14, '$supported_pretender_old_faction'),
        (str_store_troop_name_link, 13, '$g_talk_troop'),
        (setup_quest_text, 'qst_rebel_against_kingdom'),
        (str_store_string, 2, '@You promised to help {s13} claim the throne of {s14}.'),
        (call_script, 'script_start_quest', 'qst_rebel_against_kingdom', '$g_talk_troop'),
      (try_end),
      (try_begin),
        (is_between, '$players_oath_renounced_against_kingdom', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
        (neg|eq, '$players_oath_renounced_against_kingdom', '$g_talk_troop_faction'),
        (store_relation, ':var_0', 'fac_player_supporters_faction', '$players_oath_renounced_against_kingdom'),
        (val_min, ':var_0', -40),
        (call_script, 'script_set_player_relation_with_faction', '$players_oath_renounced_against_kingdom', ':var_0'),
        (call_script, 'script_update_all_notes'),
        (assign, '$g_recalculate_ais', 1),
      (try_end),
      (try_begin),
        (is_between, '$players_kingdom', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
        (neg|eq, '$players_kingdom', 'fac_player_supporters_faction'),
        (faction_get_slot, ':var_1', '$players_kingdom', 10),
        (call_script, 'script_add_log_entry', 23, 'trp_player', -1, ':var_1', '$players_kingdom'),
        (call_script, 'script_player_leave_faction', 1),
      (try_end),
      (call_script, 'script_player_join_faction', '$g_talk_troop_faction'),
      (try_begin),
        (gt, '$g_invite_offered_center', 0),
        (call_script, 'script_give_center_to_lord', '$g_invite_offered_center', 'trp_player', 0),
        (call_script, 'script_add_log_entry', 22, 'trp_player', '$g_invite_offered_center', '$g_talk_troop', '$g_talk_troop_faction'),
      (try_end),
      (call_script, 'script_add_log_entry', 21, 'trp_player', -1, '$g_talk_troop', '$g_talk_troop_faction'),
      (try_begin),
        (check_quest_active, 'qst_join_faction'),
        (eq, '$g_invite_faction_lord', '$g_talk_troop'),
        (call_script, 'script_end_quest', 'qst_join_faction'),
      (else_try),
        (check_quest_active, 'qst_join_faction'),
        (call_script, 'script_abort_quest', 'qst_join_faction', 0),
      (try_end),
      (assign, '$player_has_homage', 1),
      (assign, '$g_player_banner_granted', 1),
      (assign, '$g_invite_faction', 0),
      (assign, '$g_invite_faction_lord', 0),
      (assign, '$g_invite_offered_center', 0),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_give_conclude_2', [], 'I have great hopes for you {playername}. I know you shall prove yourself worthy of the trust I have placed in you.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_ask_enter_service', [
      (str_store_faction_name, 5, '$g_talk_troop_faction'),
    ], 'Heh, a wise move, {playername}. With loyal service, a {man/woman} in my service could become wealthy and powerful, and our enemies... Well, our enemies are as wheat before a scythe. However, to enter my service you must first renounce all worldly oaths and bonds, and swear to serve only the {s5}.', 'lord_enter_service_swear', []],

  [anyone|plyr, 'lord_enter_service_swear', [], 'I do so swear, {s65}.', 'lord_enter_service_swear_accepted', []],

  [anyone|plyr, 'lord_enter_service_swear', [], 'I need some time to think about this.', 'lord_enter_service_swear_denied', []],

  [anyone, 'lord_enter_service_swear_denied', [], "Are you having me on? I've no time for games, {playername}. Make up your mind and stop wasting my time.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_enter_service_swear_accepted', [
      (str_store_faction_name, 5, '$g_talk_troop_faction'),
    ], 'Then it is my pleasure to welcome you to the service of my house. From this day on, {playername}, you are a soldier of the {s5} with all the duties and privileges that come with it.', 'lord_enter_service_swear_accepted_2', []],

  [anyone, 'lord_enter_service_swear_accepted_2', [
      (str_store_faction_name, 5, '$g_talk_troop_faction'),
    ], "I charge you with rooting out and destroying the forces of our enemies wherever you may find them. Moreover, I will have special tasks for you from time to time, as may some of my other vassal lords. Serve, fight, and honour your oaths. These things will take you far, if you've a mind for promotion. May God grant us long lives and many victories to toast in my hall!", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_ask_leave_service', [
      (ge, '$g_talk_troop_relation', 1),
    ], 'Hrm. Has your oath become burdensome, {playername}? It is unusual to request release from homage, but in respect of your fine service, I will not hold you if you truly wish to end it. Though you would be sorely missed.', 'lord_ask_leave_service_verify', []],

  [anyone, 'lord_ask_leave_service', [], 'Release from homage? Hmm, perhaps it would be for the best... However, {playername}, you must be sure that release is what you desire. This is not a thing done lightly.', 'lord_ask_leave_service_verify', []],

  [anyone|plyr, 'lord_ask_leave_service_verify', [], 'It is something I must do, {s65}.', 'lord_ask_leave_service_2', []],

  [anyone|plyr, 'lord_ask_leave_service_verify', [], 'You are right, {s65}. My place is here.', 'lord_ask_leave_service_giveup', []],

  [anyone, 'lord_ask_leave_service_giveup', [], "I am pleased to hear it, {playername}. I hope you'll banish such unworthy thoughts from your mind from now on.", 'lord_pretalk', []],

  [anyone, 'lord_ask_leave_service_2', [], 'Then you are sure?', 'lord_ask_leave_service_verify_again', []],

  [anyone|plyr, 'lord_ask_leave_service_verify_again', [], 'Yes, {s65}.', 'lord_ask_leave_service_3', []],

  [anyone|plyr, 'lord_ask_leave_service_verify_again', [], 'Of course not, {s65}. I am ever your loyal vassal.', 'lord_ask_leave_service_giveup', []],

  [anyone, 'lord_ask_leave_service_3', [], 'As you wish. I hereby declare your oaths to be null and void. You will no longer hold land or titles in my name, and you are released from your duties to my house. You are free, {playername}.', 'lord_ask_leave_service_end', [
      (call_script, 'script_add_log_entry', 23, 'trp_player', -1, '$g_talk_troop', '$g_talk_troop_faction'),
      (call_script, 'script_player_leave_faction', 1),
    ]],

  [anyone|plyr, 'lord_ask_leave_service_end', [], 'Thank you, sir. It was an honour to serve you..', 'lord_ask_leave_service_end_2', []],

  [anyone|plyr, 'lord_ask_leave_service_end', [], 'My thanks. It feels good to be {a free man/free} once again.', 'lord_ask_leave_service_end_2', []],

  [anyone, 'lord_ask_leave_service_end_2', [], 'Farewell then, {playername}, and good luck go with you.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_active_mission_1', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_lend_companion'),
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (check_quest_active, 'qst_lend_companion'),
      (quest_slot_eq, 'qst_lend_companion', 6, '$g_talk_troop'),
      (store_current_day, ':var_1'),
      (quest_get_slot, ':var_2', 'qst_lend_companion', 10),
      (ge, ':var_1', ':var_2'),
    ], 'Oh, you want your companion back? I see...', 'lord_lend_companion_end', []],

  [anyone, 'lord_active_mission_1', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_lend_companion'),
    ], '{playername}, I must beg your patience, I still have need of your companion. Please return later when things have settled.', 'lord_pretalk', []],

  [anyone, 'lord_active_mission_1', [], 'Yes, have you made any progress on it?', 'lord_active_mission_2', []],

  [anyone|plyr, 'lord_active_mission_2', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (check_quest_active, 'qst_capture_prisoners'),
      (quest_slot_eq, 'qst_capture_prisoners', 6, '$g_talk_troop'),
      (quest_get_slot, ':var_0', 'qst_capture_prisoners', 10),
      (quest_get_slot, ':var_1', 'qst_capture_prisoners', 2),
      (party_count_prisoners_of_type, ':var_2', 'p_main_party', ':var_1'),
      (ge, ':var_2', ':var_0'),
      (assign, reg1, ':var_0'),
      (str_store_troop_name_plural, 1, ':var_1'),
    ], 'Indeed. I brought you {reg1} {s1} as prisoners.', 'lord_generic_mission_thank', [
      (quest_get_slot, ':var_0', 'qst_capture_prisoners', 10),
      (quest_get_slot, ':var_1', 'qst_capture_prisoners', 2),
      (party_remove_prisoners, 'p_main_party', ':var_1', ':var_0'),
      (party_add_prisoners, '$g_encountered_party', ':var_1', ':var_0'),
      (call_script, 'script_finish_quest', 'qst_capture_prisoners', 100),
    ]],

  [anyone|plyr, 'lord_active_mission_2', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_capture_enemy_hero'),
      (assign, ':var_1', 0),
      (quest_get_slot, ':var_2', 'qst_capture_enemy_hero', 3),
      (party_get_num_prisoner_stacks, ':var_3', 'p_main_party'),
      (try_for_range, ':var_4', 0, ':var_3'),
        (party_prisoner_stack_get_troop_id, ':var_5', 'p_main_party', ':var_4'),
        (troop_is_hero, ':var_5'),
        (store_troop_faction, ':var_6', ':var_5'),
        (eq, ':var_2', ':var_6'),
        (troop_slot_eq, ':var_5', 2, 2),
        (assign, ':var_1', 1),
        (quest_set_slot, 'qst_capture_enemy_hero', 2, ':var_5'),
      (try_end),
      (eq, ':var_1', 1),
      (str_store_faction_name, 13, ':var_2'),
    ], "Oh, indeed. I've captured a lord from {s13} for you.", 'capture_enemy_hero_thank', []],

  [anyone, 'capture_enemy_hero_thank', [], "Many thanks, my friend. He will serve very well for a bargain. You've done a fine work here. Please accept these {reg5} yen for your help.", 'capture_enemy_hero_thank_2', [
      (quest_get_slot, ':var_0', 'qst_capture_enemy_hero', 2),
      (quest_get_slot, ':var_1', 'qst_capture_enemy_hero', 3),
      (party_remove_prisoners, 'p_main_party', ':var_0', 1),
      (store_relation, ':var_2', '$g_encountered_party_faction', ':var_1'),
      (try_begin),
        (neg|ge, ':var_2', 0),
        (party_add_prisoners, '$g_encountered_party', ':var_0', 1),
      (else_try),
        (troop_set_slot, ':var_0', 8, -1),
      (try_end),
      (quest_get_slot, ':var_3', 'qst_capture_enemy_hero', 22),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_3'),
      (add_xp_as_reward, 2500),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 4),
      (call_script, 'script_end_quest', 'qst_capture_enemy_hero'),
    ]],

  [anyone|plyr, 'capture_enemy_hero_thank_2', [], 'Certainly, {s65}.', 'lord_pretalk', []],

  [anyone|plyr, 'capture_enemy_hero_thank_2', [], 'It was nothing.', 'lord_pretalk', []],

  [anyone|plyr, 'capture_enemy_hero_thank_2', [], 'Give me more of a challenge next time.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_active_mission_2', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_raise_troops'),
      (quest_get_slot, ':var_1', ':var_0', 2),
      (quest_get_slot, ':var_2', ':var_0', 10),
      (party_count_companions_of_type, ':var_3', 'p_main_party', ':var_1'),
      (ge, ':var_3', ':var_2'),
      (assign, reg1, ':var_2'),
      (str_store_troop_name_plural, 13, ':var_1'),
    ], 'Indeed. I have raised {reg1} {s13}. You can take them.', 'lord_raise_troops_thank', [
      (quest_get_slot, ':var_0', 'qst_raise_troops', 2),
      (quest_get_slot, ':var_1', 'qst_raise_troops', 10),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 8),
      (party_remove_members, 'p_main_party', ':var_0', ':var_1'),
      (call_script, 'script_end_quest', 'qst_raise_troops'),
      (troop_get_slot, ':var_2', '$g_talk_troop', 10),
      (gt, ':var_2', 0),
      (party_add_members, ':var_2', ':var_0', ':var_1'),
    ]],

  [anyone, 'lord_raise_troops_thank', [], "These men may well turn the tide in my plans, {playername}. I am confident you've trained them well. My thanks and my compliments to you.", 'lord_raise_troops_thank_2', []],

  [anyone|plyr, 'lord_raise_troops_thank_2', [], 'Well, the lads are at your command now, sir. I am sure you will take good care of them.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_active_mission_2', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_collect_taxes'),
      (check_quest_succeeded, 'qst_collect_taxes'),
      (eq, '$qst_collect_taxes_halve_taxes', 0),
      (quest_get_slot, ':var_1', 'qst_collect_taxes', 22),
      (store_mul, ':var_2', ':var_1', 8),
      (val_div, ':var_2', 10),
      (store_troop_gold, ':var_3', 'trp_player'),
      (ge, ':var_3', ':var_2'),
      (assign, reg19, ':var_1'),
      (quest_get_slot, ':var_4', 'qst_collect_taxes', 1),
      (str_store_party_name, 3, ':var_4'),
    ], 'Here are all the taxes from {s3}. It comes up to {reg19} yen.', 'lord_collect_taxes_success', []],

  [anyone|plyr, 'lord_active_mission_2', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_collect_taxes'),
      (check_quest_succeeded, 'qst_collect_taxes'),
      (eq, '$qst_collect_taxes_halve_taxes', 1),
      (quest_get_slot, ':var_1', 'qst_collect_taxes', 22),
      (store_mul, ':var_2', ':var_1', 95),
      (val_div, ':var_2', 100),
      (store_troop_gold, ':var_3', 'trp_player'),
      (ge, ':var_3', ':var_2'),
      (assign, reg19, ':var_1'),
      (quest_get_slot, ':var_4', 'qst_collect_taxes', 1),
      (str_store_party_name, 3, ':var_4'),
    ], 'Here are the taxes from {s3}. It comes up to {reg19} yen.', 'lord_collect_taxes_half_success', []],

  [anyone|plyr, 'lord_active_mission_2', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_collect_taxes'),
      (check_quest_failed, 'qst_collect_taxes'),
      (quest_get_slot, ':var_1', 'qst_collect_taxes', 22),
      (store_troop_gold, ':var_2', 'trp_player'),
      (ge, ':var_2', ':var_1'),
      (assign, reg19, ':var_1'),
      (quest_get_slot, ':var_3', 'qst_collect_taxes', 1),
      (str_store_party_name, 3, ':var_3'),
    ], 'Unfortunately, a revolt broke up while I was collecting the taxes. I could only collect {reg19} yen.', 'lord_collect_taxes_fail', []],

  [anyone, 'lord_collect_taxes_success', [
      (quest_get_slot, ':var_0', 'qst_collect_taxes', 22),
      (store_mul, ':var_1', ':var_0', 8),
      (val_div, ':var_1', 10),
      (assign, reg20, ':var_1'),
      (store_sub, reg21, ':var_0', ':var_1'),
    ], 'Well done, {playername}, very well done indeed! You were truly the right {man/person} for the job. I promised you a fifth of the taxes, so that amounts to {reg21} yen. If you give me {reg20} yen, you may keep the difference. A good result for everyone, eh?', 'lord_pretalk', [
      (troop_remove_gold, 'trp_player', reg20),
      (quest_set_slot, 'qst_collect_taxes', 22, 0),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 4),
      (call_script, 'script_end_quest', 'qst_collect_taxes'),
    ]],

  [anyone, 'lord_collect_taxes_half_success', [
      (quest_get_slot, ':var_0', 'qst_collect_taxes', 22),
      (val_mul, ':var_0', 95),
      (val_div, ':var_0', 100),
      (assign, reg20, ':var_0'),
    ], "What?! Is this some scheme of yours, {playername}? That's less than half the taxes I'm owed! You have let them get away with murder as well as my money. What a farce! You can forget the money I promised you, I'm taking {reg20} yen from what you collected, and you're lucky I'm leaving you a few coins for honour's sake.", 'lord_pretalk', [
      (troop_remove_gold, 'trp_player', reg20),
      (quest_set_slot, 'qst_collect_taxes', 22, 0),
      (call_script, 'script_end_quest', 'qst_collect_taxes'),
    ]],

  [anyone, 'lord_collect_taxes_fail', [], "God, what a bloody mess you've gotten us into, {playername}.This could turn very ugly if I do not take immediate action.I certainly hope you're not here expecting to be paid for failure.Hand over my {reg19} yen, if you please, and end our business together.", 'lord_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
      (quest_get_slot, ':var_0', 'qst_collect_taxes', 22),
      (troop_remove_gold, 'trp_player', ':var_0'),
      (quest_set_slot, 'qst_collect_taxes', 22, 0),
      (call_script, 'script_end_quest', 'qst_collect_taxes'),
    ]],

  [anyone|plyr, 'lord_active_mission_2', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_hunt_down_fugitive'),
      (check_quest_succeeded, 'qst_hunt_down_fugitive'),
      (quest_get_slot, ':var_1', 'qst_hunt_down_fugitive', 1),
      (str_store_party_name, 3, ':var_1'),
      (quest_get_slot, ':var_2', 'qst_hunt_down_fugitive', 13),
      (call_script, 'script_get_name_from_dna_to_s50', ':var_2'),
      (str_store_string, 4, 50),
    ], 'I found {s4} hiding at {s3} and gave him his punishment.', 'lord_hunt_down_fugitive_success', []],

  [anyone|plyr, 'lord_active_mission_2', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_hunt_down_fugitive'),
      (check_quest_failed, 'qst_hunt_down_fugitive'),
    ], "I'm afraid he got away.", 'lord_hunt_down_fugitive_fail', []],

  [anyone, 'lord_hunt_down_fugitive_success', [], "And we'll all be a lot better off without him! Thank you, {playername}, for removing this long-festering thorn from my side. 'Tis good to know you can be trusted to handle things with an appropriate level of tactfulness. A bounty I promised, and a bounty you shall have. 300 yen and not a copper less!", 'lord_hunt_down_fugitive_success_2', [
      (add_xp_as_reward, 300),
    ]],

  [anyone|plyr, 'lord_hunt_down_fugitive_success_2', [], 'Let me take the money, {s65}. Thank you.', 'lord_hunt_down_fugitive_reward_accept', []],

  [anyone|plyr, 'lord_hunt_down_fugitive_success_2', [], "This is blood money. I can't accept it.", 'lord_hunt_down_fugitive_reward_reject', []],

  [anyone, 'lord_hunt_down_fugitive_reward_accept', [], "Of course, {playername}. Here you are. Once again, you've my thanks for ridding me of that {s44}.", 'lord_pretalk', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 52),
      (val_add, ':var_0', 'str_lord_insult_default'),
      (str_store_string, 44, ':var_0'),
      (call_script, 'script_troop_add_gold', 'trp_player', 300),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (call_script, 'script_end_quest', 'qst_hunt_down_fugitive'),
    ]],

  [anyone, 'lord_hunt_down_fugitive_reward_reject', [], "You are a {man/woman} for whom justice is its own reward, eh? As you wish it, {playername}, as you wish it. An honourable sentiment, to be true. Regardless, you've my thanks for ridding me of that {s44}.", 'lord_pretalk', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 52),
      (val_add, ':var_0', 'str_lord_insult_default'),
      (str_store_string, 44, ':var_0'),
      (call_script, 'script_change_player_honor', 3),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (call_script, 'script_end_quest', 'qst_hunt_down_fugitive'),
    ]],

  [anyone, 'lord_hunt_down_fugitive_fail', [], 'It is a sad day when that {s44} manages to avoid the hand of justice yet again. I thought you would be able to do this, {playername}. Clearly I was wrong.', 'lord_pretalk', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 52),
      (val_add, ':var_0', 'str_lord_insult_default'),
      (str_store_string, 44, ':var_0'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
      (call_script, 'script_end_quest', 'qst_hunt_down_fugitive'),
    ]],

  [anyone|plyr, 'lord_active_mission_2', [], 'I am still working on it.', 'lord_active_mission_3', []],

  [anyone|plyr, 'lord_active_mission_2', [], "I am afraid I won't be able to do this quest.", 'lord_mission_failed', []],

  [anyone, 'lord_active_mission_3', [], 'Good. Remember, I am counting on you.', 'lord_pretalk', []],

  [anyone, 'lord_mission_failed', [], '{s43}', 'lord_pretalk', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_lord_mission_failed_default'),
      (store_partner_quest, ':var_0'),
      (call_script, 'script_abort_quest', ':var_0', 1),
    ]],

  [anyone, 'lord_suggest_action_ask', [], 'What do you suggest?', 'lord_suggest_action', []],

  [anyone|plyr, 'lord_suggest_action', [], 'I want to join your faction.', 'lord_suggest_join_faction', []],

  [anyone, 'lord_suggest_join_faction', [], 'Alright then.', 'lord_give_oath_5', []],

  [anyone|plyr, 'lord_suggest_action', [], 'Cheat:I want to know your leaded party ID.', 'lord_suggest_learn_party_id', []],

  [anyone, 'lord_suggest_learn_party_id', [
      (troop_get_slot, reg0, '$g_talk_troop', 10),
    ], 'It is {reg0}.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_suggest_action', [
      (eq, '$players_kingdom', '$g_talk_troop_faction'),
    ], "I want to be your kingdom's marshall.", 'lord_suggest_become_marshall', []],

  [anyone, 'lord_suggest_become_marshall', [], 'Alright then.', 'lord_pretalk', [
      (faction_set_slot, '$g_talk_troop_faction', 7, 'trp_player'),
      (faction_set_slot, '$g_talk_troop_faction', 4, 0),
      (assign, '$g_recalculate_ais', 1),
    ]],

  [anyone|plyr, 'lord_suggest_action', [
      (neg|eq, '$talk_context', 4),
    ], 'Let us attack an enemy town or castle.', 'lord_suggest_attack_enemy_castle', []],

  [anyone|plyr, 'lord_suggest_action', [
      (neg|eq, '$talk_context', 4),
    ], 'Let us return back to a friendly town.', 'lord_suggest_go_to_friendly_town', []],

  [anyone|plyr, 'lord_suggest_action', [
      (neg|eq, '$talk_context', 4),
    ], 'Let us attack an enemy war party.', 'lord_suggest_attack_enemy_party', []],

  [anyone|plyr, 'lord_suggest_action', [
      (eq, '$talk_context', 4),
    ], 'Let us lift this siege.', 'lord_suggest_lift_siege', []],

  [anyone|plyr, 'lord_suggest_action', [
      (neg|eq, '$talk_context', 4),
    ], 'Follow me.', 'lord_suggest_follow_me', []],

  [anyone|plyr, 'lord_suggest_action', [
      (neg|eq, '$talk_context', 4),
    ], 'Follow someone.', 'lord_suggest_follow_other', []],

  [anyone|plyr, 'lord_suggest_action', [
      (neg|eq, '$talk_context', 4),
    ], 'Raid a village.', 'lord_suggest_raid_village', []],

  [anyone|plyr, 'lord_suggest_action', [], 'Like me.', 'lord_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 20),
    ]],

  [anyone, 'lord_suggest_lift_siege', [], 'As you wish, {playername}.', 'close_window', [
      (call_script, 'script_party_set_ai_state', '$g_talk_troop_party', -1),
      (party_leave_cur_battle, '$g_talk_troop_party'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_suggest_go_to_friendly_town', [], 'Hmm. Which town or castle do you suggest we go to?', 'lord_suggest_go_to_friendly_town2', []],

  [77823, 'lord_suggest_go_to_friendly_town2', [
      (store_repeat_object, ':var_0'),
      (this_or_next|party_slot_eq, ':var_0', 0, 2),
      (party_slot_eq, ':var_0', 0, 3),
      (neg|eq, ':var_0', '$g_encountered_party'),
      (store_faction_of_party, ':var_1', ':var_0'),
      (eq, ':var_1', '$g_talk_troop_faction'),
      (str_store_party_name, 1, ':var_0'),
    ], '{s1}', 'lord_suggest_go_to_friendly_town3', [
      (store_repeat_object, '$town_suggested_to_go_to'),
    ]],

  [anyone|plyr, 'lord_suggest_go_to_friendly_town2', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'lord_suggest_go_to_friendly_town3', [
      (str_store_party_name, 1, '$town_suggested_to_go_to'),
    ], 'Very well, we go to {s1}.', 'lord_pretalk', [
      (call_script, 'script_party_set_ai_state', '$g_talk_troop_party', 7, '$town_suggested_to_go_to'),
    ]],

  [anyone, 'lord_suggest_attack_enemy_party', [], 'Hmm. Which party do you suggest we attack?', 'lord_suggest_attack_enemy_party2', []],

  [77823, 'lord_suggest_attack_enemy_party2', [
      (store_repeat_object, ':var_0'),
      (party_slot_eq, ':var_0', 0, 13),
      (party_is_active, ':var_0'),
      (store_faction_of_party, ':var_1', ':var_0'),
      (store_relation, ':var_2', ':var_1', '$g_talk_troop_faction'),
      (neg|gt, ':var_2', -10),
      (call_script, 'script_get_closest_walled_center', ':var_0'),
      (assign, ':var_3', reg0),
      (str_store_party_name, 3, ':var_3'),
      (str_store_faction_name, 2, ':var_1'),
      (str_store_party_name, 1, ':var_0'),
    ], '{s1} of {s2} around {s3}', 'lord_suggest_attack_enemy_party3', [
      (store_repeat_object, '$suggested_to_attack_party'),
    ]],

  [anyone|plyr, 'lord_suggest_attack_enemy_party2', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'lord_suggest_attack_enemy_party3', [
      (str_store_party_name, 1, '$suggested_to_attack_party'),
    ], 'As you wish, we will attack {s1}.', 'lord_pretalk', [
      (call_script, 'script_party_set_ai_state', '$g_talk_troop_party', 10, '$suggested_to_attack_party'),
    ]],

  [anyone, 'lord_suggest_attack_enemy_castle', [], 'Hmm. Which one do you suggest we attack?', 'lord_suggets_attack_enemy_castle2', []],

  [77823, 'lord_suggets_attack_enemy_castle2', [
      (store_repeat_object, ':var_0'),
      (this_or_next|party_slot_eq, ':var_0', 0, 2),
      (party_slot_eq, ':var_0', 0, 3),
      (store_faction_of_party, ':var_1', ':var_0'),
      (store_relation, ':var_2', ':var_1', '$g_talk_troop_faction'),
      (neg|gt, ':var_2', -10),
      (str_store_faction_name, 2, ':var_1'),
      (str_store_party_name, 1, ':var_0'),
    ], '{s1} of {s2}', 'lord_suggets_attack_enemy_castle3', [
      (store_repeat_object, '$suggested_to_attack_center'),
    ]],

  [anyone|plyr, 'lord_suggets_attack_enemy_castle2', [], 'Never mind my lord.', 'lord_pretalk', []],

  [anyone, 'lord_suggets_attack_enemy_castle3', [
      (str_store_party_name, 1, '$suggested_to_attack_center'),
    ], "That should be possible. Very well, we'll attack {s1}.", 'lord_pretalk', [
      (call_script, 'script_party_set_ai_state', '$g_talk_troop_party', 1, '$suggested_to_attack_center'),
    ]],

  [anyone, 'lord_suggest_raid_village', [], 'Hmm. Which village do you suggest we attack?', 'lord_suggest_raid_village_2', []],

  [77823, 'lord_suggest_raid_village_2', [
      (store_repeat_object, ':var_0'),
      (party_slot_eq, ':var_0', 0, 4),
      (store_faction_of_party, ':var_1', ':var_0'),
      (store_relation, ':var_2', ':var_1', '$g_talk_troop_faction'),
      (neg|gt, ':var_2', -10),
      (str_store_faction_name, 2, ':var_1'),
      (str_store_party_name, 1, ':var_0'),
    ], '{s1} of {s2}', 'lord_suggest_raid_village_3', [
      (store_repeat_object, '$suggested_to_attack_center'),
    ]],

  [anyone|plyr, 'lord_suggest_raid_village_2', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'lord_suggest_raid_village_3', [
      (str_store_party_name, 1, '$suggested_to_attack_center'),
    ], "That should be possible. Very well, we'll attack {s1}.", 'lord_pretalk', [
      (call_script, 'script_party_set_ai_state', '$g_talk_troop_party', 5, '$suggested_to_attack_center'),
    ]],

  [anyone, 'lord_suggest_follow_me', [], "Aye, I'll follow you.", 'lord_pretalk', [
      (party_set_slot, '$g_talk_troop_party', 30, 'p_main_party'),
      (call_script, 'script_party_decide_next_ai_state_under_command', '$g_talk_troop_party'),
    ]],

  [anyone, 'lord_suggest_follow_other', [], 'Who do you want me to follow?', 'lord_suggest_follow_other_2', []],

  [77823, 'lord_suggest_follow_other_2', [
      (store_repeat_object, ':var_0'),
      (party_slot_eq, ':var_0', 0, 13),
      (neg|eq, ':var_0', '$g_talk_troop'),
      (store_faction_of_party, ':var_1', ':var_0'),
      (eq, ':var_1', '$g_talk_troop_faction'),
      (str_store_party_name, 1, ':var_0'),
    ], '{s1}', 'lord_suggest_follow_other_3', [
      (store_repeat_object, '$town_suggested_to_go_to'),
    ]],

  [anyone|plyr, 'lord_suggest_follow_other_2', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'lord_suggest_follow_other_3', [
      (str_store_party_name, 1, '$town_suggested_to_go_to'),
    ], 'As you wish, I shall be accompanying {s1}.', 'lord_pretalk', [
      (party_set_slot, '$g_talk_troop_party', 30, '$town_suggested_to_go_to'),
      (call_script, 'script_party_decide_next_ai_state_under_command', '$g_talk_troop_party'),
    ]],

  [anyone|plyr, 'lord_suggest_action', [], "Nothing, {s65}. It's not important.", 'lord_pretalk', []],

  [266239, 'lord_request_mission_ask', [
      (eq, '$players_kingdom', 0),
      (ge, '$g_talk_troop_faction_relation', 0),
      (ge, '$g_talk_troop_relation', 0),
      (troop_slot_ge, 'trp_player', 7, 30),
      (neg|faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
      (faction_get_slot, ':var_0', '$g_talk_troop_faction', 31),
      (assign, ':var_1', 0),
      (try_for_range, ':var_2', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
        (faction_slot_eq, '$g_talk_troop_faction', 21, 0),
        (store_relation, ':var_3', '$g_talk_troop_faction', ':var_2'),
        (neg|ge, ':var_3', 0),
        (val_add, ':var_1', 1),
      (try_end),
      (ge, ':var_1', 1),
      (store_current_hours, ':var_4'),
      (store_add, ':var_5', ':var_0', 168),
      (val_add, ':var_0', 24),
      (ge, ':var_4', ':var_0'),
      (store_random_in_range, ':var_6', 0, 100),
      (this_or_next|neg|ge, ':var_6', 20),
      (ge, ':var_4', ':var_5'),
    ], 'Warning: This line should never display.', 'lord_propose_mercenary', [
      (store_current_hours, ':var_0'),
      (faction_set_slot, '$g_talk_troop_faction', 31, ':var_0'),
    ]],

  [anyone, 'lord_propose_mercenary', [
      (call_script, 'script_party_calculate_strength', 'p_main_party', 0),
      (assign, ':var_0', reg0),
      (val_add, ':var_0', 100),
      (call_script, 'script_round_value', ':var_0'),
      (assign, ':var_0', reg0),
      (assign, '$temp', ':var_0'),
      (faction_get_slot, ':var_1', '$g_talk_troop_faction', 10),
      (neg|eq, ':var_1', '$g_talk_troop'),
      (str_store_faction_name, 9, '$g_talk_troop_faction'),
      (str_store_troop_name, 10, ':var_1'),
    ], "As it happens, {playername}, I promised {s10} that I would hire a company of mercenaries for an upcoming campaign. What do you say to entering the service of {s9} as a mercenary captain? I've no doubt that you would be up to the task.", 'lord_mercenary_service', []],

  [anyone|plyr, 'lord_mercenary_service', [], "I'm not interested, thank you.", 'lord_mercenary_service_reject', []],

  [anyone|plyr, 'lord_mercenary_service', [], "Aye, I'll join {s9}.", 'lord_mercenary_service_accept', []],

  [anyone|plyr, 'lord_mercenary_service', [], "I'm interested. Please tell me more.", 'lord_mercenary_elaborate_pay', []],

  [anyone, 'lord_mercenary_service_accept', [
      (str_store_faction_name, 9, '$g_talk_troop_faction'),
    ], 'Perfect. Of course you shall have to make a formal declaration of allegiance, and give your oath that you and your company will remain in service to {s9} for a period of no less than three months.', 'lord_mercenary_service_verify', []],

  [anyone|plyr, 'lord_mercenary_service_verify', [], 'As you wish. Your enemies are my enemies.', 'lord_mercenary_service_verify_2', []],

  [anyone|plyr, 'lord_mercenary_service_verify', [], 'On second thought, forget it.', 'lord_mercenary_service_reject', []],

  [anyone, 'lord_mercenary_service_verify_2', [], "That will do. You've made a wise choice, my friend. {s9} does well by its loyal fighters, you will receive many rewards for your service.", 'lord_mercenary_service_accept_3', [
      (call_script, 'script_troop_add_gold', 'trp_player', '$temp'),
      (store_current_hours, ':var_0'),
      (store_add, '$mercenary_service_next_pay_time', ':var_0', 168),
      (assign, '$mercenary_service_accumulated_pay', 0),
      (store_current_day, ':var_1'),
      (store_add, '$mercenary_service_next_renew_day', ':var_1', 90),
      (call_script, 'script_player_join_faction', '$g_talk_troop_faction'),
      (str_store_faction_name, 9, '$g_talk_troop_faction'),
    ]],

  [anyone, 'lord_mercenary_service_accept_3', [], 'Now, I suggest you prepare for a serious campaign. Train and equip your soldiers as best you can in the meantime, and respond quickly when you are summoned for duty.', 'lord_pretalk', []],

  [anyone, 'lord_mercenary_service_reject', [
      (str_store_faction_name, 9, '$g_talk_troop_faction'),
    ], "I'm very sorry to hear that. You'll find no better place than {s9}, be sure of that.", 'lord_pretalk', []],

  [anyone, 'lord_mercenary_elaborate_pay', [
      (assign, reg12, '$temp'),
    ], "I can offer you a contract for three months. At the end of those three, it can be extended month by month. An initial sum of {reg12} yen will be paid to you to seal the contract. After that, you'll receive wages from {s10} each week, according to the number and quality of the soldiers in your company. You still have your rights to battlefield loot and salvage, as well as any prisoners you capture. War can be very profitable at times...", 'lord_mercenary_elaborate_1', [
      (faction_get_slot, ':var_0', '$g_talk_troop_faction', 10),
      (str_store_troop_name, 10, ':var_0'),
    ]],

  [anyone, 'lord_mercenary_service_elaborate_duty', [], "Duties... There are only a few, none of them difficult. The very first thing is to declare your allegiance. An oath of loyalty to our cause. Once that's done, you shall be required to fulfill certain responsibilities. You'll participate in military campaigns, fulfill any duties given to you by your commanders, and most of all you shall attack the enemies of our kingdom wherever you might find them.", 'lord_mercenary_elaborate_1', [
      (faction_get_slot, ':var_0', '$g_talk_troop_faction', 10),
      (str_store_troop_name, 10, ':var_0'),
    ]],

  [anyone|plyr, 'lord_mercenary_elaborate_1', [], 'And what about my duties as a mercenary?', 'lord_mercenary_service_elaborate_duty', []],

  [anyone|plyr, 'lord_mercenary_elaborate_1', [], 'Can I hold on to any castles I take?', 'lord_mercenary_elaborate_castle', []],

  [anyone|plyr, 'lord_mercenary_elaborate_1', [
      (neg|troop_slot_ge, 'trp_player', 13, 1),
    ], 'Can I fly my own banner?', 'lord_mercenary_elaborate_banner', []],

  [anyone|plyr, 'lord_mercenary_elaborate_1', [], 'How much will you pay me for my service?', 'lord_mercenary_elaborate_pay', []],

  [anyone|plyr, 'lord_mercenary_elaborate_1', [], 'Sounds good. I wish to enter your service as a mercenary.', 'lord_mercenary_service_accept', []],

  [anyone|plyr, 'lord_mercenary_elaborate_1', [], 'Apologies, my sword is not for hire.', 'lord_mercenary_service_reject', []],

  [anyone, 'lord_mercenary_elaborate_castle', [
      (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
    ], 'Only my loyal vassals can own lands and castles in my realm. A mercenary can not be trusted with such a responsibility. However, after serving for some time, you can swear homage to me and become my vassal. Then you will be rewarded with a fief.', 'lord_mercenary_elaborate_1', []],

  [anyone, 'lord_mercenary_elaborate_castle', [], 'Only loyal vassals of {s10} can own lands and castles. You understand, a simple mercenary cannot be trusted with such responsibility. However, after serving for some time, you may earn the right to swear homage to {s10} and become his vassal. Then you would be rewarded with a fief.', 'lord_mercenary_elaborate_1', []],

  [anyone, 'lord_mercenary_elaborate_banner', [
      (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
    ], 'Only my noble vassals have the honour of carrying their own banners. However, after some time in mercenary service, you may earn the opportunity to swear homage to me and become my vassal, gaining the right to choose a banner of your own and fight under it in battle.', 'lord_mercenary_elaborate_1', []],

  [anyone, 'lord_mercenary_elaborate_banner', [], 'Only noble vassals of {s10} have the honour of carrying their own banners. However, after some time of mercenary service, perhaps you can earn the opportunity to swear homage to {s10} and become his vassal, gaining the right to choose a banner of your own and fight under it in battle.', 'lord_mercenary_elaborate_1', []],

  [anyone, 'lord_request_mission_ask', [
      (store_partner_quest, ':var_0'),
      (ge, ':var_0', 0),
    ], "You still haven't finished the last job I gave you, {playername}. You should be working on that, not asking me for other things to do.", 'lord_pretalk', []],

  [anyone, 'lord_request_mission_ask', [
      (troop_slot_eq, '$g_talk_troop', 20, 1),
    ], "I don't have any other jobs for you right now.", 'lord_pretalk', []],

  [266239, 'lord_request_mission_ask', [], 'A task?', 'lord_tell_mission', [
      (call_script, 'script_get_random_quest', '$g_talk_troop'),
      (assign, '$random_quest_no', reg0),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_deliver_message'),
    ], 'I need to send a letter to {s13} who should be currently at {s4}. If you will be heading towards there, would you deliver it to him? The letter needs to be in his hands in 30 days.', 'lord_mission_deliver_message', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (quest_get_slot, ':var_1', '$random_quest_no', 1),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_troop_name_link, 13, ':var_0'),
      (str_store_party_name_link, 4, ':var_1'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to take a message to {s13}. {s13} was believed to be at {s4} when you were given this quest.'),
    ]],

  [anyone|plyr, 'lord_mission_deliver_message', [], 'Certainly, I intend to pass by {s4} and it would be no trouble.', 'lord_mission_deliver_message_accepted', []],

  [anyone|plyr, 'lord_mission_deliver_message', [], "I doubt I'll be seeing {s13} anytime soon, {s65}. You'd best send it with someone else.", 'lord_mission_deliver_message_rejected', []],

  [anyone|plyr, 'lord_mission_deliver_message', [], 'I am no errand boy, sir. Hire a courier for your trivialities.', 'lord_mission_deliver_message_rejected_rudely', []],

  [anyone, 'lord_mission_deliver_message_accepted', [], "I appreciate it, {playername}. Here's the letter, and a small sum to cover your travel expenses. Give my regards to {s13} when you see him.", 'close_window', [
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_troop_add_gold', 'trp_player', 30),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_mission_deliver_message_rejected', [], 'Ah, all right then. Well, I am sure I will find someone else.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_mission_deliver_message_rejected_rudely', [], "Hm, is this how you respond to a polite request for a small favor? A poor show, {playername}. I didn't know you would take offence.", 'lord_mission_deliver_message_rejected_rudely_2', []],

  [anyone|plyr, 'lord_mission_deliver_message_rejected_rudely_2', [], 'Then you shall know better from now on.', 'lord_mission_deliver_message_rejected_rudely_3', []],

  [anyone|plyr, 'lord_mission_deliver_message_rejected_rudely_2', [], "Forgive my temper, {s65}. I'll deliver your letter.", 'lord_mission_deliver_message_accepted', []],

  [anyone, 'lord_mission_deliver_message_rejected_rudely_3', [], 'All right. I will remember that.', 'close_window', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -4),
      (quest_set_slot, '$random_quest_no', 25, 150),
      (troop_set_slot, '$g_talk_troop', 20, 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_deliver_message_to_enemy_lord'),
    ], 'I need to deliver a letter to {s13} of {s15}, who must be at {s4} currently. If you are going towards there, would you deliver my letter to him? The letter needs to reach him in 40 days.', 'lord_mission_deliver_message', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (quest_get_slot, ':var_1', '$random_quest_no', 1),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_troop_name_link, 13, ':var_0'),
      (str_store_party_name_link, 4, ':var_1'),
      (store_troop_faction, ':var_2', ':var_0'),
      (str_store_faction_name_link, 15, ':var_2'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to take a message to {s13} of {s15}. {s13} was believed to be at {s4} when you were given this quest.'),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_escort_lady'),
    ], "There is a small thing... My {s17} {s13} is due for a visit to her relatives at {s14}. The visit has been postponed several times already with all the trouble on the roads, but this time she is adamant about going. So, I want to at least make sure she's well-guarded. I trust you well, {playername} so I would be very grateful if you could escort her to {s14} and make sure she arrives safe and sound.", 'lord_mission_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 4),
      (quest_get_slot, ':var_1', '$random_quest_no', 1),
      (try_begin),
        (troop_slot_eq, '$g_talk_troop', 33, ':var_0'),
        (str_store_string, 17, 'str_daughter'),
      (else_try),
        (str_store_string, 17, 'str_wife'),
      (try_end),
      (str_store_troop_name_link, 11, '$g_talk_troop'),
      (str_store_troop_name_link, 13, ':var_0'),
      (str_store_party_name_link, 14, ':var_1'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s11} asked you to escort his {s17} {s13} to {s14}.'),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_deal_with_bandits_at_lords_village'),
    ], "A group of bandits have taken refuge in my village of {s1}. They are plundering nearby farms, and getting rich and fat stealing my taxes and feasting on my cattle.I'd like nothing better than to go out there and teach them a lesson, but I have my hands full at the moment, so I can't do anything about it.", 'lord_mission_deal_with_bandits_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (str_store_party_name_link, 15, ':var_0'),
      (str_store_troop_name_link, 13, '$g_talk_troop'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s13} asked you to deal with the bandits who are occupying the village of {s15} and then report back to him.'),
    ]],

  [anyone|plyr, 'lord_mission_deal_with_bandits_told', [], 'Worry not, I can go to {s1} and deal with these scum for you.', 'lord_mission_deal_with_bandits_accepted', []],

  [anyone|plyr, 'lord_mission_deal_with_bandits_told', [], 'You shall have to find help elsewhere, I am too busy.', 'lord_mission_deal_with_bandits_rejected', []],

  [anyone, 'lord_mission_deal_with_bandits_accepted', [], 'Will you do that? Know that, I will be grateful to you. Here is some money for the expenses of your campaign. Make an example of those {s44}s.', 'close_window', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 52),
      (val_add, ':var_0', 'str_lord_insult_default'),
      (str_store_string, 44, ':var_0'),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_troop_add_gold', 'trp_player', 200),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_mission_deal_with_bandits_rejected', [], 'Ah... Very well then, forget I brought it up.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_raise_troops'),
    ], "No lord should have to admit this, {playername}, but I was inspecting my soldiers the other day and there are men here who don't know which end of a sword to hold. {s44} You are a warrior of renown, {playername}. Will you train some troops for me? I would be grateful to you.", 'lord_tell_mission_raise_troops', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 52),
      (val_add, ':var_0', 'str_troop_train_request_default'),
      (str_store_string, 44, ':var_0'),
    ]],

  [anyone|plyr, 'lord_tell_mission_raise_troops', [], 'How many men do you need?', 'lord_tell_mission_raise_troops_2', []],

  [anyone, 'lord_tell_mission_raise_troops_2', [], 'If you can raise {reg1} {s14} and bring them to me, that will probably be enough.', 'lord_mission_raise_troops_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (quest_get_slot, reg1, '$random_quest_no', 10),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_troop_name_plural, 14, ':var_0'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to raise {reg1} {s14} and bring them to him.'),
    ]],

  [anyone|plyr, 'lord_mission_raise_troops_told', [
      (quest_get_slot, reg1, '$random_quest_no', 10),
    ], "Of course, {s65}. Give me {reg1} fresh recruits and I'll train them to be {s14}.", 'lord_mission_raise_troops_accepted', []],

  [anyone|plyr, 'lord_mission_raise_troops_told', [], 'I am too busy these days to train anyone.', 'lord_mission_raise_troops_rejected', []],

  [anyone, 'lord_mission_raise_troops_accepted', [], "You've taken a weight off my shoulders, {playername}. I shall tell my sergeants to send you the recruits and attach them to your command. Also, I'll advance you some money to help with expenses. Here, this purse should do it. Thank you for your help.", 'close_window', [
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_troop_add_gold', 'trp_player', 100),
      (quest_get_slot, ':var_0', '$random_quest_no', 4),
      (quest_get_slot, ':var_1', '$random_quest_no', 10),
      (party_add_members, 'p_main_party', ':var_0', ':var_1'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_mission_raise_troops_rejected', [], 'Oh, of course. I had expected as much. Well, good luck to you then.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_collect_taxes'),
      (assign, reg9, 0),
      (try_begin),
        (quest_get_slot, ':var_0', '$random_quest_no', 1),
        (party_slot_eq, ':var_0', 0, 3),
        (assign, reg9, 1),
      (try_end),
    ], "You probably know that I am the lord of the {reg9?town:village} of {s3}. However, it has been months since {s3} has delivered the taxes and rents due me as its rightful lord. Apparently the populace there has grown unruly lately and I need someone to go there and remind them of their obligations. And to . . . persuade them if they won't listen. If you go there and raise the taxes they owe me, I will grant you one-fifth of everything you collect.", 'lord_mission_collect_taxes_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_party_name_link, 3, ':var_0'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to collect taxes from {s3}. He offered to leave you one-fifth of all the money you collect there.'),
    ]],

  [anyone|plyr, 'lord_mission_collect_taxes_told', [], 'A fair offer, {s65}. We have an agreement.', 'lord_mission_collect_taxes_accepted', []],

  [anyone|plyr, 'lord_mission_collect_taxes_told', [], "Forgive me, I don't have the time.", 'lord_mission_collect_taxes_rejected', []],

  [anyone, 'lord_mission_collect_taxes_accepted', [], 'Welcome news, {playername}. I will entrust this matter to you. Remember, those {reg9?townsmen:peasants} are foxy beasts, they will make every excuse not to pay me my rightful incomes. Do not let them fool you.', 'close_window', [
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (assign, '$g_leave_encounter', 1),
      (assign, reg9, 0),
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (try_begin),
        (party_slot_eq, ':var_0', 0, 3),
        (assign, reg9, 1),
      (try_end),
    ]],

  [anyone, 'lord_mission_collect_taxes_rejected', [], 'Oh, yes. Well, good luck to you then.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_hunt_down_fugitive'),
    ], "I have something you could help with, an issue with the lawless villain known as {s4}.  He murdered one of my men and has been on the run from his judgment ever since. I can't let him get away with avoiding justice, so I've put a bounty of 300 yen on his head. Friends of the murdered man reckon that this assassin may have taken refuge with his kinsmen at {s3}. You might be able to hunt him down and give him what he deserves, and claim the bounty for yourself.", 'lord_mission_hunt_down_fugitive_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (quest_get_slot, ':var_1', '$random_quest_no', 13),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_party_name_link, 3, ':var_0'),
      (call_script, 'script_get_name_from_dna_to_s50', ':var_1'),
      (str_store_string, 4, 50),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to hunt down a fugitive named {s4}. He is currently believed to be at {s3}.'),
    ]],

  [anyone|plyr, 'lord_mission_hunt_down_fugitive_told', [], 'Then I will hunt him down and execute the law.', 'lord_mission_hunt_down_fugitive_accepted', []],

  [anyone|plyr, 'lord_mission_hunt_down_fugitive_told', [], 'I am too busy to go after him at the moment.', 'lord_mission_hunt_down_fugitive_rejected', []],

  [anyone, 'lord_mission_hunt_down_fugitive_accepted', [], "That's excellent, {playername}. I will be grateful to you and so will the family of the man he murdered. And of course the bounty on his head will be yours if you can get him. Well, good hunting to you.", 'close_window', [
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_mission_hunt_down_fugitive_rejected', [], 'As you wish, {playername}.I suppose there are plenty of bounty hunters around to get the job done . . .', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_kill_local_merchant'),
    ], "The wretched truth is that I owe a considerable sum of money to one of the merchants here in {s3}. I've no intention of paying it back, of course, but that loud-mouthed fool is making a terrible fuss about it. He even had the audacity to come and threaten me -- me! -- with a letter of complaint to the trade guilds and bankers. Why, he'd ruin my good reputation! So I need a {man/woman} I can trust, someone who will guarantee the man's silence. For good.", 'lord_mission_told_kill_local_merchant', [
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_party_name_link, 3, '$current_town'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to assassinate a local merchant at {s3}.'),
    ]],

  [anyone|plyr, 'lord_mission_told_kill_local_merchant', [], "Worry not, he shan't breathe a word.", 'lord_mission_accepted_kill_local_merchant', []],

  [anyone|plyr, 'lord_mission_told_kill_local_merchant', [], "I'm no common murderer, sir. Find someone else for your dirty job.", 'lord_mission_rejected', []],

  [anyone, 'lord_mission_accepted_kill_local_merchant', [], "Very good. I trust in your skill and discretion, {playername}. Do not disappoint me. Go now and wait for my word, I'll send you a message telling when and where you can catch the merchant. Dispose of him for me and I shall reward you generously.", 'close_window', [
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (assign, '$g_leave_town', 1),
      (assign, '$qst_kill_local_merchant_center', '$current_town'),
      (rest_for_hours, 10, 4, 0),
      (finish_mission),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_meet_spy_in_enemy_town'),
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (str_store_party_name, 13, ':var_0'),
      (store_faction_of_party, ':var_1'),
      (str_store_faction_name, 14, ':var_1'),
    ], "I have a sensitive matter which needs tending to, {playername}, and no trustworthy retainers to take care of it. The fact is that I have a spy in {s13} to keep an eye on things for me, and report anything that might warrant my attention. Every week I send someone to collect the spy's reports and bring them back to me. The job's yours if you wish it.", 'lord_mission_told_meet_spy_in_enemy_town', []],

  [anyone|plyr, 'lord_mission_told_meet_spy_in_enemy_town', [], "I don't mind a bit of skullduggery. Count me in.", 'quest_meet_spy_in_enemy_town_accepted', []],

  [anyone|plyr, 'lord_mission_told_meet_spy_in_enemy_town', [], "I must decline. This cloak-and-dagger work isn't fit for me.", 'quest_meet_spy_in_enemy_town_rejected', []],

  [anyone, 'quest_meet_spy_in_enemy_town_accepted', [], 'Excellent! Make your way to {s13} as soon as you can, the spy will be waiting.', 'quest_meet_spy_in_enemy_town_accepted_response', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (quest_get_slot, ':var_1', '$random_quest_no', 10),
      (store_sub, ':var_2', ':var_1', 'str_secret_sign_1'),
      (val_add, ':var_2', 'str_countersign_1'),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_string, 11, ':var_1'),
      (str_store_string, 12, ':var_2'),
      (str_store_party_name_link, 13, ':var_0'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} has asked you to meet with a spy in {s13}.'),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_cf_center_get_free_walker', ':var_0'),
      (call_script, 'script_center_set_walker_to_type', ':var_0', reg0, 3),
      (str_store_item_name, 14, '$spy_item_worn'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'quest_meet_spy_in_enemy_town_accepted_response', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (str_store_party_name_link, 13, ':var_0'),
    ], '{s13} is heavily defended. How can I get close without being noticed?', 'quest_meet_spy_in_enemy_town_accepted_2', []],

  [anyone, 'quest_meet_spy_in_enemy_town_accepted_2', [], "You shall have to use stealth. Take care to avoid enemy strongholds, villages and patrols, and don't bring too many men with you. If you fail to sneak in the first time, give it a while for the garrison to lower its guard again, or you may have a difficult time infiltrating the town.", 'quest_meet_spy_in_enemy_town_accepted_response', []],

  [anyone|plyr, 'quest_meet_spy_in_enemy_town_accepted_response', [], 'How will I recognise the spy?', 'quest_meet_spy_in_enemy_town_accepted_3', []],

  [anyone, 'quest_meet_spy_in_enemy_town_accepted_3', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (str_store_party_name_link, 13, ':var_0'),
      (troop_get_type, reg7, '$spy_quest_troop'),
      (quest_get_slot, ':var_1', '$random_quest_no', 10),
      (store_sub, ':var_2', ':var_1', 'str_secret_sign_1'),
      (val_add, ':var_2', 'str_countersign_1'),
      (str_store_string, 11, ':var_1'),
      (str_store_string, 12, ':var_2'),
    ], "Once you get to {s13} you must talk to the locals, the spy will be one of them. If you think you've found the spy, say the phrase '{s11}' The spy will respond with the phrase '{s12}' Thus you will know the other, and {reg7?she:he} will give you any information {reg7?she:he}'s gathered in my service.", 'quest_meet_spy_in_enemy_town_accepted_response', []],

  [anyone|plyr, 'quest_meet_spy_in_enemy_town_accepted_response', [], 'Will I be paid?', 'quest_meet_spy_in_enemy_town_accepted_4', []],

  [anyone, 'quest_meet_spy_in_enemy_town_accepted_4', [], "Of course, I have plenty of silver in my coffers for loyal {men/women} like you. Do well by me, {playername}, and you'll rise high.", 'quest_meet_spy_in_enemy_town_accepted_response', []],

  [anyone|plyr, 'quest_meet_spy_in_enemy_town_accepted_response', [], 'I know what to do. Farewell, my lord.', 'quest_meet_spy_in_enemy_town_accepted_end', []],

  [anyone, 'quest_meet_spy_in_enemy_town_accepted_end', [
      (quest_get_slot, ':var_0', '$random_quest_no', 10),
      (store_sub, ':var_1', ':var_0', 'str_secret_sign_1'),
      (val_add, ':var_1', 'str_countersign_1'),
      (str_store_string, 11, ':var_0'),
      (str_store_string, 12, ':var_1'),
    ], "Good luck, {playername}. Remember, the secret phrase is '{s11}' The counterphrase is '{s12}' Bring any reports back to me, and I'll compensate you for your trouble.", 'lord_pretalk', []],

  [anyone, 'quest_meet_spy_in_enemy_town_rejected', [], 'As you wish, {playername}, but I strongly advise you to forget anything I told you about any spies. They do not exist, have never existed, and no one will ever find them. Remember that.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_raid_caravan_to_start_war'),
      (quest_get_slot, ':var_0', '$random_quest_no', 3),
      (str_store_faction_name_link, 13, ':var_0'),
    ], "This peace with {s13} ill suits me, {playername}. We've let those swine have their way for far too long. Now they get stronger with each passing and their arrogance knows no bounds. I say, we must wage war on them before it's too late! Unfortunately, some of the bleeding hearts among our realm's lords are blocking a possible declaration of war. Witless cowards with no stomach for blood.", 'lord_mission_told_raid_caravan_to_start_war', []],

  [anyone|plyr, 'lord_mission_told_raid_caravan_to_start_war', [], 'You are right, {s65}, but what can we do?', 'lord_mission_tell_raid_caravan_to_start_war_2', []],

  [anyone|plyr, 'lord_mission_told_raid_caravan_to_start_war', [], 'I disagree, sir. Peace is prefarable to war.', 'quest_raid_caravan_to_start_war_rejected_1', []],

  [anyone, 'lord_mission_tell_raid_caravan_to_start_war_2', [
      (quest_get_slot, ':var_0', '$random_quest_no', 3),
      (str_store_faction_name_link, 13, ':var_0'),
    ], "Ah, 'tis good to hear someone who understands! As a matter of fact, there is something we can do, {playername}. A little bit of provocation. The dogs in {s13} are very fond of their merchant caravans, and rely on them overmuch. If one of our war parties managed to enter their territory and pillage some of their caravans, they would have ample cause to declare war on our kingdom. And then, well, even the cowards among us must rise to defend themselves. So what do you say? Are you interested?", 'lord_mission_tell_raid_caravan_to_start_war_3', []],

  [anyone|plyr, 'lord_mission_tell_raid_caravan_to_start_war_3', [], 'An excellent plan. Count me in.', 'quest_raid_caravan_to_start_war_accepted', []],

  [anyone|plyr, 'lord_mission_tell_raid_caravan_to_start_war_3', [], "Why don't you raid the caravans yourself?", 'lord_mission_tell_raid_caravan_to_start_war_4', []],

  [anyone, 'lord_mission_tell_raid_caravan_to_start_war_4', [], "Well, {playername}, some of the lords in our kingdom won't like the idea of someone inciting a war without their consent. They are already looking for an excuse to get at me, and if I did this they could make me pay for it dearly. You, on the other hand, are young and well liked and daring, so you might just get away with it. And of course I will back you up and defend your actions against your opponents. All in all, a few lords might be upset at your endeavour, but I am sure you won't be bothered with that.", 'lord_mission_tell_raid_caravan_to_start_war_5', []],

  [anyone|plyr, 'lord_mission_tell_raid_caravan_to_start_war_5', [], 'Then I will go and raid those caravans!', 'quest_raid_caravan_to_start_war_accepted', []],

  [anyone|plyr, 'lord_mission_tell_raid_caravan_to_start_war_5', [], "I don't like this. Find yourself someone else to take the blame for your schemes.", 'quest_raid_caravan_to_start_war_rejected_2', []],

  [anyone, 'quest_raid_caravan_to_start_war_accepted', [], "Very good! Now, don't forget that you must capture and loot at least {reg13} caravans to make sure that those fools in {s13} get really infuriated. Once you do that, return to me and make sure you are not captured by their patrols. If they catch you, our plan will fail without a doubt and you will be facing a long time in prisons. Now, good luck and good hunting to you.", 'close_window', [
      (quest_get_slot, ':var_0', '$random_quest_no', 3),
      (quest_get_slot, ':var_1', '$random_quest_no', 10),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_faction_name_link, 13, ':var_0'),
      (assign, reg13, ':var_1'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to capture and loot {reg13} caravans so as to provoke a war with {s13}.'),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 5),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'quest_raid_caravan_to_start_war_rejected_1', [], 'Ah, you think so? But how long will your precious peace last? Not long, believe me.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'quest_raid_caravan_to_start_war_rejected_2', [], 'Hm. As you wish, {playername}. I thought you had some fire in you, but it seems I was wrong.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_bring_back_runaway_serfs'),
    ], "Well, some of the serfs working my fields in {s4} have run away. The ungrateful swine, I let them plough my fields and rent my cottages, and this is how they repay me! From what I've been hearing, they're running to {s3} as fast as they can, and have split up into three groups to try and avoid capture. I want you to capture all three groups and fetch them back to {s4} by whatever means necessary. I should really have them hanged for attempting to escape, but we need hands for the upcoming harvest, so I'll let them go off this time with a good beating.", 'lord_mission_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (quest_get_slot, ':var_1', '$random_quest_no', 7),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_party_name_link, 3, ':var_0'),
      (str_store_party_name_link, 4, ':var_1'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to catch the three groups of runaway serfs and bring them back to {s4}, alive and breathing. He said that all three groups are heading towards {s3}.'),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_follow_spy'),
    ], 'I have good information that a man in this very town is actually an enemy spy. He should be seized and hanged for his impudence, but we also believe that very soon he will leave town to meet with his master, the man to whom the spy feeds all his little whispers. The spy himself is of little import, but the master is a dangerous man, and could tell us a great deal if we could only get our hands on him...', 'lord_tell_mission_follow_spy', []],

  [anyone, 'lord_tell_mission_follow_spy', [], 'I want you to wait here until the spy leaves town. Then you must follow him, stealthily, to the meeting place. You must take absolute care not to be seen by the spy on your way, else he may suspect foul play and turn back. When the master appears, you must ambush and arrest them and bring the pair back to me. Alive, if you please.', 'lord_tell_mission_follow_spy_2', []],

  [anyone|plyr, 'lord_tell_mission_follow_spy_2', [], "I'll do it, {s65}.", 'lord_tell_mission_follow_spy_accepted', []],

  [anyone|plyr, 'lord_tell_mission_follow_spy_2', [], 'No, this skulking is not for me.', 'lord_tell_mission_follow_spy_rejected', []],

  [anyone, 'lord_tell_mission_follow_spy_accepted', [], "Good, I'm sure you'll do a fine job of it. One of my men will point the spy out to you when he leaves, so you will know the man to follow. Remember, I want them both, and I want them alive.", 'close_window', [
      (str_store_troop_name_link, 11, '$g_talk_troop'),
      (str_store_party_name_link, 12, '$g_encountered_party'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s11} asked you to follow the spy that will leave {s12}. Be careful not to let the spy see you on the way, or he may get suspicious and turn back. Once the spy meets with his accomplice, you are to capture them and bring them back to {s11}.'),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (spawn_around_party, 'p_main_party', 'pt_spy_partners'),
      (assign, '$qst_follow_spy_spy_partners_party', reg0),
      (party_set_position, '$qst_follow_spy_spy_partners_party', 63),
      (party_set_ai_behavior, '$qst_follow_spy_spy_partners_party', 0),
      (party_set_flags, '$qst_follow_spy_spy_partners_party', 65536, 0),
      (set_spawn_radius, 0),
      (spawn_around_party, '$g_encountered_party', 'pt_spy'),
      (assign, '$qst_follow_spy_spy_party', reg0),
      (party_set_ai_behavior, '$qst_follow_spy_spy_party', 1),
      (party_set_ai_object, '$qst_follow_spy_spy_party', '$qst_follow_spy_spy_partners_party'),
      (party_set_flags, '$qst_follow_spy_spy_party', 65536, 0),
      (assign, '$g_leave_town', 1),
      (rest_for_hours, 2, 4, 0),
    ]],

  [anyone, 'lord_tell_mission_follow_spy_rejected', [], 'A shame. Well, carry on as you were, {playername}...', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_capture_enemy_hero'),
    ], "There is a difficult job I need done, {playername}, and you may be the {man/one} who can carry it off. I need someone to capture one of the noble lords of {s13} and bring him to me. Afterwards, I'll be able to exchange him in return for a relative of mine held by {s13}. It is a simple enough job, but whomever you choose will be guarded by an elite band of personal retainers. Are you up for a fight?", 'lord_tell_mission_capture_enemy_hero', [
      (quest_get_slot, ':var_0', '$random_quest_no', 3),
      (str_store_faction_name, 13, ':var_0'),
    ]],

  [anyone|plyr, 'lord_tell_mission_capture_enemy_hero', [], 'Consider it done, {s65}.', 'lord_tell_mission_capture_enemy_hero_accepted', []],

  [anyone|plyr, 'lord_tell_mission_capture_enemy_hero', [], 'I must refuse, {s65}. I am not a kidnapper.', 'lord_tell_mission_capture_enemy_hero_rejected', []],

  [anyone, 'lord_tell_mission_capture_enemy_hero_accepted', [], "I like your spirit! Go and bring me one of our enemies, and I'll toast your name in my hall when you return! And reward you for your efforts, of course...", 'close_window', [
      (quest_get_slot, ':var_0', '$random_quest_no', 3),
      (str_store_troop_name_link, 11, '$g_talk_troop'),
      (str_store_faction_name_link, 13, ':var_0'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s11} asked you to capture a lord from {s13}, any lord, and then drag your victim back to {s11} for safekeeping.'),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_tell_mission_capture_enemy_hero_rejected', [], 'Clearly you lack the mettle I had thought you possessed. Very well, {playername}, I will find someone else.', 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_lend_companion'),
    ], "I don't have a job for you right now, but your companion {s3} is a skilled {reg3?lass:fellow} and I need someone with {reg3?her:his} talents. Will you lend {reg3?her:him} to me for a while?", 'lord_tell_mission_lend_companion', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (quest_get_slot, ':var_1', '$random_quest_no', 10),
      (val_add, ':var_1', 1),
      (assign, reg1, ':var_1'),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_troop_name, 3, ':var_0'),
      (setup_quest_text, '$random_quest_no'),
      (troop_get_type, reg3, ':var_0'),
      (str_store_string, 2, '@{s9} asked you to lend your companion {s3} to him for a week.'),
    ]],

  [anyone|plyr, 'lord_tell_mission_lend_companion', [], 'How long will you be needing {reg3?her:him}?', 'lord_tell_mission_lend_companion_2', []],

  [anyone, 'lord_tell_mission_lend_companion_2', [], 'Just a few days, a week at most.', 'lord_mission_lend_companion_told', []],

  [anyone|plyr, 'lord_mission_lend_companion_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (str_store_troop_name, 3, ':var_0'),
    ], 'Then I will leave {s3} with you for one week.', 'lord_tell_mission_lend_companion_accepted', []],

  [anyone|plyr, 'lord_mission_lend_companion_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (str_store_troop_name, 3, ':var_0'),
    ], 'I am sorry, but I cannot do without {s3} for a whole week.', 'lord_tell_mission_lend_companion_rejected', []],

  [anyone, 'lord_tell_mission_lend_companion_accepted', [], 'I cannot thank you enough, {playername}. Worry not, your companion shall be returned to you with due haste.', 'close_window', [
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (party_remove_members, 'p_main_party', ':var_0', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_tell_mission_lend_companion_rejected', [], "Well, that's damned unfortunate, but I suppose I cannot force you or {s3} to agree. I shall have to make do without.", 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_collect_debt'),
    ], "Some time ago, I loaned out a considerable sum of money to {s3}. {reg4} yen, to be precise. He was supposed to pay it back within a month but I haven't received a copper from him since. That was months ago. If you could collect the debt from him on my behalf, I would be grateful indeed. I would even let you keep one fifth of the money for your trouble. What do you say?", 'lord_tell_mission_collect_debt', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (quest_get_slot, ':var_1', '$random_quest_no', 1),
      (quest_get_slot, reg4, '$random_quest_no', 10),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_troop_name_link, 3, ':var_0'),
      (str_store_party_name_link, 4, ':var_1'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} asked you to collect the debt of {reg4} yen {s3} owes to him. {s3} was at {s4} when you were given this quest.'),
    ]],

  [anyone|plyr, 'lord_tell_mission_collect_debt', [], 'Do you know where I can find {s3}, {s65}?', 'lord_tell_mission_collect_debt_2', []],

  [anyone, 'lord_tell_mission_collect_debt_2', [], "If you leave now, you should be able to find him at {s4}. I've no doubt that he will be suitably embarassed by his conduct and give you all the money he owes me.", 'lord_tell_mission_collect_debt_3', []],

  [anyone|plyr, 'lord_tell_mission_collect_debt_3', [], 'Then I will talk to {s3} on your behalf.', 'lord_tell_mission_collect_debt_accepted', []],

  [anyone|plyr, 'lord_tell_mission_collect_debt_3', [], 'Forgive me, {s65}, but I doubt I would be more successful than yourself.', 'lord_tell_mission_collect_debt_rejected', []],

  [anyone, 'lord_tell_mission_collect_debt_accepted', [], "You made me very happy by accepting this {playername}. Please, talk to {s3} and don't leave him without my money.", 'close_window', [
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'lord_tell_mission_collect_debt_rejected', [], "Perhaps not, {playername}. I suppose I'm never getting that money back...", 'lord_pretalk', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_incriminate_loyal_commander'),
      (quest_get_slot, ':var_0', 'qst_incriminate_loyal_commander', 2),
      (quest_get_slot, ':var_1', 'qst_incriminate_loyal_commander', 4),
      (quest_get_slot, ':var_2', 'qst_incriminate_loyal_commander', 1),
      (str_store_troop_name_link, 13, ':var_0'),
      (str_store_party_name_link, 14, ':var_2'),
      (str_store_troop_name_link, 15, ':var_1'),
    ], 'I tell you, that blubbering fool {s13} is not fit to rule {s14}. God knows he would be divested of his lands in an instant were it not for one of his loyal vassals, {s15}. As long as he has his vassal aiding him, it will be a difficult job beating him. So I need to get {s15} out of the picture, and I have a plan just to do that... With your help, naturally.', 'lord_tell_mission_incriminate_commander', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander', [], '{s66}, I am all ears.', 'lord_tell_mission_incriminate_commander_2', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander', [], "I don't wish to involve myself in anything dishonourable against {s15}.", 'lord_tell_mission_incriminate_commander_rejected', []],

  [anyone, 'lord_tell_mission_incriminate_commander_rejected', [], "Dishonourable? Bah! I was hoping I could count on you, {playername}, but you've shown me what a fool I was. I shall have to find someone whose loyalty I can trust.", 'lord_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -5),
      (call_script, 'script_change_player_honor', 2),
    ]],

  [anyone, 'lord_tell_mission_incriminate_commander_2', [], 'I have written a fake letter to {s15}, bearing my own seal, which implicates him in a conspiracy with us to stage a coup in {s14}, in my favour. If we can make {s13} believe the letter is genuine, he will deal with {s15} very swiftly. Of course, the challenge there is to convince {s13} that the letter is indeed real...', 'lord_tell_mission_incriminate_commander_3', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander_3', [], 'Please continue, {s65}...', 'lord_tell_mission_incriminate_commander_4', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander_3', [], 'No, I will not sully myself with this dishonourable scheme.', 'lord_tell_mission_incriminate_commander_rejected', []],

  [anyone, 'lord_tell_mission_incriminate_commander_4', [], "This is where you come into play. You'll take the letter to {s14}, then give it to one of your soldiers and instruct him to take it to {s15}. I will have one of my spies inform the town garrison so that your man will be arrested on his way. The guards will then find the letter and take it to {s13}. They'll torture your man, of course, to try and get the truth out of him, but all he knows is that you ordered the letter to be delivered to {s15} under the utmost secrecy. {s13} knows you serve me, and the fool will certainly believe the whole charade.", 'lord_tell_mission_incriminate_commander_5', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander_5', [], 'Is that all?', 'lord_tell_mission_incriminate_commander_7', []],

  [anyone, 'lord_tell_mission_incriminate_commander_7', [
      (str_store_troop_name, 8, '$incriminate_quest_sacrificed_troop'),
      (str_store_troop_name_plural, 9, '$incriminate_quest_sacrificed_troop'),
    ], 'There is one more thing... Your messenger must be someone trustworthy. If you sent the letter with a simple peasant, someone expendable, {s13} might suspect a plot. He may have the wits of a snail, but even a snail can see the obvious. Give the letter to someone of rank. One of your {s9}, perhaps.', 'lord_tell_mission_incriminate_commander_8', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander_8', [], "What? I can't send one of my trusted {s9} to his death!", 'lord_tell_mission_incriminate_commander_9', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander_8', [], 'Then a {s8} it will be.', 'lord_tell_mission_incriminate_commander_fin', []],

  [anyone, 'lord_tell_mission_incriminate_commander_9', [], 'Come now, {playername}. There is a place for sentimentality, but this is not it. Believe me, you shall be generously compensated, and what is the purpose of soldiers if not to die at our say-so?', 'lord_tell_mission_incriminate_commander_10', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander_10', [], 'A {s8} it is.', 'lord_tell_mission_incriminate_commander_fin', []],

  [anyone|plyr, 'lord_tell_mission_incriminate_commander_10', [], "No, I'll not sacrifice one of my chosen men.", 'lord_tell_mission_incriminate_commander_rejected', []],

  [anyone, 'lord_tell_mission_incriminate_commander_fin', [], "I can't tell you how pleased I am to hear that, {playername}. You are removing one of the greatest obstacles in my path. Here is the letter, as well as 300 yen for your expenses. Remember, there'll be more once you succeed. Much, much more...", 'lord_pretalk', [
      (quest_get_slot, ':var_0', 'qst_incriminate_loyal_commander', 2),
      (quest_get_slot, ':var_1', 'qst_incriminate_loyal_commander', 4),
      (quest_get_slot, ':var_2', 'qst_incriminate_loyal_commander', 1),
      (call_script, 'script_troop_add_gold', 'trp_player', 300),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
      (str_store_troop_name_link, 11, '$g_talk_troop'),
      (str_store_troop_name_link, 13, ':var_0'),
      (str_store_party_name_link, 14, ':var_2'),
      (str_store_troop_name_plural, 15, '$incriminate_quest_sacrificed_troop'),
      (str_store_troop_name_link, 16, ':var_1'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s11} gave you a fake letter to fool {s13} into banishing his vassal {s16}. You are to go near {s14}, give the letter to one of your {s15} and send him into the town as a messenger, believing his orders to be genuine.'),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
    ]],

  [anyone, 'lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_capture_prisoners'),
    ], "A group of my soldiers were captured in a recent skirmish with the enemy. Thankfully we have a mutual agreement of prisoner exchange, and they will release my men, but they want us to give them prisoners of equal rank and number. Prisoners I don't currently have. So, I need a good {man/warrior} to find me {reg1} {s3} as prisoners, that I may exchange them.", 'lord_mission_told', [
      (quest_get_slot, ':var_0', 'qst_capture_prisoners', 2),
      (quest_get_slot, ':var_1', 'qst_capture_prisoners', 10),
      (assign, reg1, ':var_1'),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_troop_name_by_count, 3, ':var_0', ':var_1'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s9} has requested you to bring him {reg1} {s3} as prisoners.'),
    ]],

  [anyone, 'lord_tell_mission', [], 'No {playername}. I do not need your help at this time.', 'lord_pretalk', []],

  [anyone|plyr, 'lord_mission_told', [], 'You can count on me, {s65}.', 'lord_mission_accepted', []],

  [anyone|plyr, 'lord_mission_told', [], 'I fear I cannot accept such a mission at the moment.', 'lord_mission_rejected', []],

  [anyone, 'lord_mission_accepted', [], 'Excellent, {playername}, excellent. I have every confidence in you.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
      (try_begin),
        (eq, '$random_quest_no', 'qst_escort_lady'),
        (quest_get_slot, ':var_0', '$random_quest_no', 4),
        (troop_set_slot, ':var_0', 12, 0),
        (troop_join, ':var_0'),
      (else_try),
        (eq, '$random_quest_no', 'qst_deliver_message_to_enemy_lord'),
        (call_script, 'script_troop_add_gold', 'trp_player', 10),
      (else_try),
        (eq, '$random_quest_no', 'qst_bring_back_runaway_serfs'),
        (quest_get_slot, ':var_1', '$random_quest_no', 12),
        (quest_get_slot, ':var_2', '$random_quest_no', 1),
        (quest_get_slot, ':var_3', '$random_quest_no', 9),
        (set_spawn_radius, 3),
        (spawn_around_party, ':var_1', ':var_3'),
        (assign, '$qst_bring_back_runaway_serfs_party_1', reg0),
        (party_set_ai_behavior, '$qst_bring_back_runaway_serfs_party_1', 1),
        (party_set_ai_object, '$qst_bring_back_runaway_serfs_party_1', ':var_2'),
        (party_set_flags, '$qst_bring_back_runaway_serfs_party_1', 65536, 0),
        (spawn_around_party, ':var_1', ':var_3'),
        (assign, '$qst_bring_back_runaway_serfs_party_2', reg0),
        (party_set_ai_behavior, '$qst_bring_back_runaway_serfs_party_2', 1),
        (party_set_ai_object, '$qst_bring_back_runaway_serfs_party_2', ':var_2'),
        (party_set_flags, '$qst_bring_back_runaway_serfs_party_2', 65536, 0),
        (spawn_around_party, ':var_1', ':var_3'),
        (assign, '$qst_bring_back_runaway_serfs_party_3', reg0),
        (party_set_ai_behavior, '$qst_bring_back_runaway_serfs_party_3', 1),
        (party_set_ai_object, '$qst_bring_back_runaway_serfs_party_3', ':var_2'),
        (party_set_flags, '$qst_bring_back_runaway_serfs_party_3', 65536, 0),
        (rest_for_hours, 1, 4),
      (try_end),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (try_begin),
        (eq, '$random_quest_no', 'qst_lend_surgeon'),
        (assign, '$g_leave_town_outside', 1),
        (assign, '$auto_enter_town', '$g_encountered_party'),
        (rest_for_hours, 4),
        (assign, '$lord_requested_to_talk_to', '$g_talk_troop'),
      (try_end),
    ]],

  [anyone, 'lord_mission_rejected', [], "Is that so? Well, I suppose you're just not up to the task. I shall have to look for somebody with more mettle.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
      (try_begin),
        (quest_slot_eq, '$random_quest_no', 25, 0),
        (quest_set_slot, '$random_quest_no', 25, 1),
      (try_end),
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone|plyr, 'lord_talk', [
      (troop_slot_ge, '$g_talk_troop', 8, 0),
    ], 'I must leave now.', 'lord_leave_prison', []],

  [anyone|plyr, 'lord_talk', [
      (neg|ge, '$g_talk_troop_faction_relation', 0),
    ], 'This audience is over. I leave now.', 'lord_leave', []],

  [anyone|plyr, 'lord_talk', [
      (ge, '$g_talk_troop_faction_relation', 0),
    ], 'I must beg my leave.', 'lord_leave', []],

  [anyone, 'lord_leave', [
      (neg|troop_slot_ge, '$g_talk_troop', 8, 0),
      (neg|ge, '$g_talk_troop_faction_relation', 0),
      (store_partner_quest, ':var_0'),
      (neg|ge, ':var_0', 0),
      (troop_slot_eq, '$g_talk_troop', 20, 0),
      (call_script, 'script_get_random_quest', '$g_talk_troop'),
      (assign, '$random_quest_no', reg0),
      (ge, '$random_quest_no', 0),
    ], 'Before you go, {playername}, I have something to ask of you... We may be enemies in this war, but I pray that you believe, as I do, that we can still be civil towards each other. Thus I hoped that you would be kind enough to assist me in something important to me.', 'lord_leave_give_quest', []],

  [anyone|plyr, 'lord_leave_give_quest', [], 'I am listening.', 'enemy_lord_tell_mission', []],

  [anyone, 'enemy_lord_tell_mission', [
      (eq, '$random_quest_no', 'qst_lend_surgeon'),
    ], "I have a friend here, an old warrior, who is very sick. Pestilence has infected an old battle wound, and unless he is seen to by a surgeon soon,  he will surely die. This man is dear to me, {playername}, but he's also stubborn as a hog and refuses to have anyone look at his injury because he doesn't trust the physicians here. I have heard that you've a capable surgeon with you. If you would let your surgeon come here and have a look, {reg3?she:he} may be able to convince him to give his consent to an operation. Please, I will be deeply indebted to you if you grant me this request.", 'lord_mission_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 4),
      (str_store_troop_name_link, 1, '$g_talk_troop'),
      (str_store_troop_name, 3, ':var_0'),
      (troop_get_type, reg3, ':var_0'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@Lend your experienced surgeon {s3} to {s1}.'),
    ]],

  [anyone, 'enemy_lord_tell_mission', [
      (str_store_quest_name, 7, '$random_quest_no'),
    ], 'ERROR: MATCHED WITH QUEST: {s7}.', 'close_window', []],

  [anyone, 'lord_leave_prison', [], "We'll meet again.", 'close_window', []],

  [266239, 'lord_leave', [
      (faction_slot_eq, '$g_talk_troop_faction', 10, '$g_talk_troop'),
    ], 'Of course, {playername}. Farewell.', 'close_window', [
      (eq, '$talk_context', 2),
      (assign, '$g_leave_encounter', 1),
    ]],

  [266239, 'lord_leave', [
      (ge, '$g_talk_troop_relation', 10),
    ], 'Good journeys to you, {playername}.', 'close_window', [
      (eq, '$talk_context', 2),
      (assign, '$g_leave_encounter', 1),
    ]],

  [266239, 'lord_leave', [
      (ge, '$g_talk_troop_faction_relation', 0),
    ], 'Yes, yes. Farewell.', 'close_window', [
      (eq, '$talk_context', 2),
      (assign, '$g_leave_encounter', 1),
    ]],

  [266239, 'lord_leave', [], 'We will meet again.', 'close_window', [
      (eq, '$talk_context', 2),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'member_chat', [
      (troop_slot_eq, '$g_talk_troop', 2, 4),
    ], 'Are you enjoying the journey, {s65}?', 'lady_journey_1', []],

  [anyone, 'lady_journey_1', [], 'I am doing quite fine, {playername}. Thank you for your concern.', 'close_window', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 4),
      (check_quest_active, 'qst_duel_for_lady'),
      (check_quest_succeeded, 'qst_duel_for_lady'),
      (quest_slot_eq, 'qst_duel_for_lady', 6, '$g_talk_troop'),
      (neg|gt, '$talk_context', 4),
      (quest_get_slot, ':var_0', 'qst_duel_for_lady', 2),
      (str_store_troop_name_link, 13, ':var_0'),
    ], "My dear {playername}, how joyous to see you again! I heard you gave that vile {s13} a well-deserved lesson. I hope he never forgets his humiliation. I've a reward for you, but I fear it's little compared to what you've done for me.", 'lady_qst_duel_for_lady_succeeded_1', []],

  [anyone|plyr, 'lady_qst_duel_for_lady_succeeded_1', [], 'Oh, it will just have to do.', 'lady_qst_duel_for_lady_succeeded_2', [
      (str_store_string, 10, '@Then take it, with my eternal thanks. You are a noble {man/woman}. I will never forget that you helped me in my time of need.'),
    ]],

  [anyone|plyr, 'lady_qst_duel_for_lady_succeeded_1', [], '{s66}, this is far too much!', 'lady_qst_duel_for_lady_succeeded_2', [
      (str_store_string, 10, '@Forgive me, {playername}, but I must insist you accept it. The money means little to me, and I owe you so much. Here, take it, and let us speak no more of this.'),
      (call_script, 'script_change_player_honor', 1),
    ]],

  [anyone|plyr, 'lady_qst_duel_for_lady_succeeded_1', [], 'Please, {s65}, no reward is necessary.', 'lady_qst_duel_for_lady_succeeded_2', [
      (str_store_string, 10, '@{playername}, what a dear {man/woman} you are, but I will not allow you to refuse this. I owe you far more than I can say, and I am sure you can put this money to far better use than I.'),
      (call_script, 'script_change_player_honor', 2),
    ]],

  [anyone, 'lady_qst_duel_for_lady_succeeded_2', [], '{s10}', 'lady_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 10),
      (add_xp_as_reward, 1000),
      (call_script, 'script_troop_add_gold', 'trp_player', 2000),
      (call_script, 'script_end_quest', 'qst_duel_for_lady'),
    ]],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 4),
      (check_quest_active, 'qst_duel_for_lady'),
      (check_quest_failed, 'qst_duel_for_lady'),
      (quest_slot_eq, 'qst_duel_for_lady', 6, '$g_talk_troop'),
      (neg|gt, '$talk_context', 4),
      (quest_get_slot, ':var_0', 'qst_duel_for_lady', 2),
      (str_store_troop_name_link, 13, ':var_0'),
    ], 'I was told that you sought satisfaction from {s13} to prove my innocence, {playername}. It was a fine gesture, and I thank you for your efforts.', 'lady_qst_duel_for_lady_failed', []],

  [anyone|plyr, 'lady_qst_duel_for_lady_failed', [], 'I beg your forgiveness for my defeat, {s65}...', 'lady_qst_duel_for_lady_failed_2', []],

  [anyone, 'lady_qst_duel_for_lady_failed_2', [], 'It matters not, dear {playername}. You tried. The truth cannot be proven at the point of a sword, but you willingly put your life at stake for my honour. That alone will convince many of my innocence.', 'lady_pretalk', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 6),
      (add_xp_as_reward, 400),
      (call_script, 'script_end_quest', 'qst_duel_for_lady'),
    ]],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 4),
      (check_quest_active, 'qst_escort_lady'),
      (eq, '$talk_context', 10),
      (quest_slot_eq, 'qst_escort_lady', 4, '$g_talk_troop'),
    ], 'Thank you for escorting me here, {playername}. Please accept this gift as a token of my gratitude. I hope we shall meet again sometime in the future.', 'lady_escort_lady_succeeded', [
      (quest_get_slot, ':var_0', 'qst_escort_lady', 1),
      (add_xp_as_reward, 300),
      (call_script, 'script_troop_add_gold', 'trp_player', 250),
      (call_script, 'script_end_quest', 'qst_escort_lady'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 2),
      (troop_set_slot, '$g_talk_troop', 12, ':var_0'),
      (remove_member_from_party, '$g_talk_troop'),
    ]],

  [anyone|plyr, 'lady_escort_lady_succeeded', [], 'It was an honor to serve you, {s65}.', 'close_window', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 4),
      (neg|gt, '$talk_context', 4),
      (check_quest_active, 'qst_rescue_lord_by_replace'),
      (check_quest_succeeded, 'qst_rescue_lord_by_replace'),
      (quest_slot_eq, 'qst_rescue_lord_by_replace', 6, '$g_talk_troop'),
      (troop_get_slot, ':var_0', '$g_talk_troop', 31),
      (try_begin),
        (gt, ':var_0', 0),
        (str_store_string, 17, 'str_father'),
      (else_try),
        (str_store_string, 17, 'str_husband'),
      (try_end),
    ], 'Oh, {playername}, you brought him back to me! Thank you ever so much for rescuing my {s17}. Please, take this as some small repayment for your noble deed.', 'lady_generic_mission_succeeded', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 8),
      (add_xp_as_reward, 2000),
      (call_script, 'script_troop_add_gold', 'trp_player', 1500),
      (call_script, 'script_end_quest', 'qst_rescue_lord_by_replace'),
    ]],

  [anyone|plyr, 'lady_generic_mission_succeeded', [], 'Always an honour to serve, {s65}.', 'lady_pretalk', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 4),
      (eq, '$g_talk_troop_met', 0),
      (neg|gt, '$talk_context', 4),
    ], "I say, you don't look familiar...", 'lady_premeet', []],

  [anyone|plyr, 'lady_premeet', [], 'I am {playername}.', 'lady_meet', []],

  [anyone|plyr, 'lady_premeet', [], 'My name is {playername}. At your service.', 'lady_meet', []],

  [anyone, 'lady_meet', [], "{playername}? I do not believe I've heard of you before.", 'lady_meet_end', []],

  [anyone, 'lady_meet_end', [], 'Can I help you with anything?', 'lady_talk', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 4),
      (neg|gt, '$talk_context', 4),
    ], 'Yes?', 'lady_talk', []],

  [anyone, 'lady_pretalk', [], 'Anything else?', 'lady_talk', []],

  [anyone|plyr, 'lady_talk', [
      (store_partner_quest, ':var_0'),
      (neg|ge, ':var_0', 0),
    ], 'Is there anything I can do to win your favour?', 'lady_ask_for_quest', [
      (call_script, 'script_get_random_quest', '$g_talk_troop'),
      (assign, '$random_quest_no', reg0),
    ]],

  [anyone, 'lady_ask_for_quest', [
      (troop_slot_eq, '$g_talk_troop', 20, 1),
    ], "I don't have anything else for you to do right now.", 'lady_pretalk', []],

  [anyone, 'lady_ask_for_quest', [
      (eq, '$random_quest_no', 'qst_rescue_lord_by_replace'),
    ], 'Oh, I fear I may never see my {s17}, {s13}, again... He is a prisoner in the dungeon of {s14}. We have tried to negotiate his ransom, but it has been set too high. We can never hope to raise that much money without selling everything we own, and God knows {s13} would rather spend his life in prison than make us destitute. Instead I came up with a plan to get him out of there, but it requires someone to make a great sacrifice, and so far my pleas have fallen on deaf ears...', 'lady_mission_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (quest_get_slot, ':var_1', '$random_quest_no', 2),
      (try_begin),
        (troop_get_slot, ':var_2', '$g_talk_troop', 30),
        (gt, ':var_2', 0),
        (str_store_string, 17, 'str_husband'),
      (else_try),
        (str_store_string, 17, 'str_father'),
      (try_end),
      (str_store_troop_name, 11, '$g_talk_troop'),
      (str_store_troop_name_link, 13, ':var_1'),
      (str_store_party_name_link, 14, ':var_0'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s11} asked you to rescue her {s17}, {s13}, from {s14} by switching clothes and taking his place in prison.'),
    ]],

  [anyone, 'lady_ask_for_quest', [
      (eq, '$random_quest_no', 'qst_deliver_message_to_prisoner_lord'),
    ], 'My poor {s17}, {s13}, is a prisoner in the {s14} dungeons. The only way we can talk to each other is by exchanging letters whenever we can, but the journey is so dangerous that we get little chance to do so. Please, would you deliver one for me?', 'lady_mission_told', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (quest_get_slot, ':var_1', '$random_quest_no', 2),
      (try_begin),
        (troop_get_slot, ':var_2', '$g_talk_troop', 30),
        (gt, ':var_2', 0),
        (str_store_string, 17, 'str_husband'),
      (else_try),
        (str_store_string, 17, 'str_father'),
      (try_end),
      (str_store_troop_name, 11, '$g_talk_troop'),
      (str_store_troop_name_link, 13, ':var_1'),
      (str_store_party_name_link, 14, ':var_0'),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@{s11} asked you to deliver a message to {s13}, who is imprisoned at {s14}.'),
    ]],

  [anyone, 'lady_ask_for_quest', [
      (eq, '$random_quest_no', 'qst_duel_for_lady'),
    ], "Dear {playername}, you are kind to ask, but you know little of my troubles and I can't possibly ask you to throw yourself into danger on my behalf.", 'lady_quest_duel_for_lady', []],

  [anyone|plyr, 'lady_quest_duel_for_lady', [], 'Tell me what the problem is, and I can make my own decision.', 'lady_quest_duel_for_lady_2', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (str_store_troop_name, 11, '$g_talk_troop'),
      (str_store_troop_name_link, 13, ':var_0'),
      (str_store_string, 2, "@You agreed to challenge {s13} to defend {s11}'s honour."),
      (setup_quest_text, '$random_quest_no'),
    ]],

  [anyone, 'lady_quest_duel_for_lady_2', [], "Very well, as you wish it... My husband has made certain enemies in his life, {playername}. One of the most insidious is {s13}. He is going around making terrible accusations against me, impugning my honour at every turn! Because he cannot harm my husband directly, he is using me as a target to try and stain our name. You should hear the awful things he's said! I only wish there was someone brave enough to make him recant his slander, but {s13} is a very fine swordsman, and he's widely feared...", 'lady_quest_duel_for_lady_3', []],

  [anyone|plyr, 'lady_quest_duel_for_lady_3', [], 'I fear him not, {s65}. I will make him take back his lies.', 'lady_quest_duel_for_lady_3_accepted', []],

  [anyone, 'lady_quest_duel_for_lady_3_accepted', [], "Oh! I can't ask that of you, {playername}, but... I would be forever indebted to you, and you are so sure. It would mean so much if you would defend my honour. Thank you a thousand times, all my prayers and my favour go with you.", 'close_window', [
      (quest_get_slot, ':var_0', '$random_quest_no', 2),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
      (call_script, 'script_report_quest_troop_positions', '$random_quest_no', ':var_0', 3),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', 3),
    ]],

  [anyone|plyr, 'lady_quest_duel_for_lady_3', [], "If he's that dangerous, perhaps maybe it would be better to ignore him...", 'lady_quest_duel_for_lady_3_rejected', []],

  [anyone, 'lady_quest_duel_for_lady_3_rejected', [], "Oh... Perhaps you're right, {playername}. I should let go of these silly childhood ideas of chivalry and courage. {Men/People} are not like that, not anymore. Good day to you.", 'close_window', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
    ]],

  [anyone, 'lady_ask_for_quest', [], "No, {playername}, I've no need for a champion right now.", 'lady_pretalk', []],

  [anyone|plyr, 'lady_mission_told', [], 'As you wish it, {s65}, it shall be done.', 'lady_mission_accepted', []],

  [anyone|plyr, 'lady_mission_told', [], '{s66}, I fear I cannot help you right now.', 'lady_mission_rejected', []],

  [anyone, 'lady_mission_accepted', [], 'You are a true {gentleman/lady}, {playername}. Thank you so much for helping me', 'close_window', [
      (try_begin),
        (eq, '$random_quest_no', 'qst_deliver_message_to_prisoner_lord'),
        (call_script, 'script_troop_add_gold', 'trp_player', 10),
      (try_end),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
    ]],

  [anyone, 'lady_mission_rejected', [], "You'll not help a woman in need? You should be ashamed, {playername}... Please leave me, I have some important embroidery to catch up.", 'close_window', [
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', -1),
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone|plyr, 'lady_talk', [], 'I want to improve my relation with a lord. Can you help me?', 'lady_restore_relation', []],

  [anyone, 'lady_restore_relation', [
      (neg|gt, '$g_talk_troop_relation', 0),
    ], "{playername}, I don't know you well enough to act on your behalf. I am sorry.", 'lady_pretalk', []],

  [anyone, 'lady_restore_relation', [], 'Hmm. I guess you got on the wrong side of somebody. Very well, who do you want to restore your relation with?', 'lady_restore_relation_2', []],

  [81919, 'lady_restore_relation_2', [
      (store_repeat_object, ':var_0'),
      (is_between, ':var_0', 'trp_kingdom_1_lord', 'trp_heroes_end'),
      (store_troop_faction, ':var_1', ':var_0'),
      (eq, '$g_talk_troop_faction', ':var_1'),
      (call_script, 'script_troop_get_player_relation', ':var_0'),
      (neg|ge, reg0, 0),
      (str_store_troop_name, 1, ':var_0'),
    ], '{s1}', 'lady_restore_relation_2b', [
      (store_repeat_object, '$troop_to_restore_relations_with'),
    ]],

  [anyone|plyr, 'lady_restore_relation_2', [], 'Never mind. I get along with everyone well enough.', 'lady_pretalk', []],

  [anyone, 'lady_restore_relation_2b', [
      (str_store_troop_name, 10, '$troop_to_restore_relations_with'),
    ], 'Well I can try to help you there. I am sure a few expensive gifts will make {s10} look at you more favorably.', 'lady_restore_relation_3', []],

  [anyone, 'lady_restore_relation_3', [
      (str_store_troop_name, 10, '$troop_to_restore_relations_with'),
      (assign, '$lady_restore_cost_1', 1000),
      (assign, '$lady_restore_cost_2', 2000),
      (assign, '$lady_restore_cost_3', 3000),
      (assign, reg10, '$lady_restore_cost_1'),
      (assign, reg11, '$lady_restore_cost_2'),
      (assign, reg12, '$lady_restore_cost_3'),
      (troop_get_type, reg4, '$troop_to_restore_relations_with'),
    ], 'You can improve your relation with {s10} by sending {reg4?her:him} a gift worth {reg10} yen. But if you can afford spending {reg11} yen on the gift, it would make a good impression on {reg4?her:him}. And if you can go up to {reg12} yen, that would really help smooth things out.', 'lady_restore_relation_4', []],

  [anyone|plyr, 'lady_restore_relation_4', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', '$lady_restore_cost_1'),
      (assign, reg10, '$lady_restore_cost_1'),
    ], 'I think a gift of {reg10} yen will do.', 'lady_restore_relation_5', [
      (assign, '$temp', 1),
      (assign, '$temp_2', '$lady_restore_cost_1'),
    ]],

  [anyone|plyr, 'lady_restore_relation_4', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', '$lady_restore_cost_2'),
      (assign, reg11, '$lady_restore_cost_2'),
    ], 'Maybe I can afford {reg11} yen.', 'lady_restore_relation_5', [
      (assign, '$temp', 2),
      (assign, '$temp_2', '$lady_restore_cost_2'),
    ]],

  [anyone|plyr, 'lady_restore_relation_4', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', '$lady_restore_cost_3'),
      (assign, reg12, '$lady_restore_cost_3'),
    ], 'In that case, I am ready to spend {reg12} yen.', 'lady_restore_relation_5', [
      (assign, '$temp', 3),
      (assign, '$temp_2', '$lady_restore_cost_3'),
    ]],

  [anyone|plyr, 'lady_restore_relation_4', [], "I don't think I can afford a gift at the moment.", 'lady_restore_relation_cant_afford', []],

  [anyone, 'lady_restore_relation_5', [], "Excellent. Then I'll choose an appropriate gift for you and send it to {s10} with your compliments. I am sure {reg4?she:he} will appreciate the gesture.", 'lady_restore_relation_6', [
      (troop_remove_gold, 'trp_player', '$temp_2'),
      (call_script, 'script_change_player_relation_with_troop', '$troop_to_restore_relations_with', '$temp'),
      (troop_get_type, reg4, '$troop_to_restore_relations_with'),
    ]],

  [anyone|plyr, 'lady_restore_relation_6', [], 'Thank you for your help, madame.', 'lady_pretalk', []],

  [anyone, 'lady_restore_relation_cant_afford', [], "I am afraid, I can't be of much help in that case, {playername}. I am sorry.", 'lady_pretalk', []],

  [anyone|plyr, 'lady_talk', [], 'I must beg my leave.', 'lady_leave', []],

  [266239, 'lady_leave', [], 'Farewell, {playername}.', 'close_window', [
      (eq, '$talk_context', 2),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'convince_begin', [], "I still don't see why I should accept what you're asking of me.", 'convince_options', [
      (quest_get_slot, '$convince_value', '$g_convince_quest', 19),
    ]],

  [anyone|plyr, 'convince_options', [
      (assign, reg8, '$convince_value'),
    ], "Then I'll make it worth your while. ({reg8} yen)", 'convince_bribe', []],

  [anyone|plyr, 'convince_options', [
      (store_div, '$convince_relation_penalty', '$convince_value', 300),
      (val_add, '$convince_relation_penalty', 1),
      (assign, reg9, '$convince_relation_penalty'),
    ], 'Please, do it for the sake of our friendship. (-{reg9} to relation)', 'convince_friendship', []],

  [anyone|plyr, 'convince_options', [], 'Let me try and convince you. (Persuasion)', 'convince_persuade_begin', []],

  [anyone|plyr, 'convince_options', [], 'Never mind.', 'lord_pretalk', []],

  [anyone, 'convince_bribe', [], "Mmm, a generous gift to my coffers would certainly help matters... {reg8} yen should do it. If you agree, then I'll go with your suggestion.", 'convince_bribe_verify', []],

  [anyone|plyr, 'convince_bribe_verify', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (neg|ge, ':var_0', '$convince_value'),
    ], "I'm afraid my finances will not allow for such a gift.", 'convince_bribe_cant_afford', []],

  [anyone|plyr, 'convince_bribe_verify', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', '$convince_value'),
    ], 'Very well, please accept these {reg8} yen as a token of my gratitude.', 'convince_bribe_goon', []],

  [anyone|plyr, 'convince_bribe_verify', [], 'Let me think about this some more.', 'convince_begin', []],

  [anyone, 'convince_bribe_cant_afford', [], 'Ah. In that case, there is little I can do, unless you have some further argument to make.', 'convince_options', []],

  [anyone, 'convince_bribe_goon', [], 'My dear {playername}, your generous gift has led me to reconsider what you ask, and I have come to appreciate the wisdom of your proposal.', 'convince_accept', [
      (troop_remove_gold, 'trp_player', '$convince_value'),
    ]],

  [anyone, 'convince_friendship', [
      (store_add, ':var_0', 5, '$convince_relation_penalty'),
      (ge, '$g_talk_troop_relation', ':var_0'),
    ], "You've done well by me in the past, {playername}, and for that I will go along with your request, but know that I do not like you using our relationship this way.", 'convince_friendship_verify', []],

  [anyone|plyr, 'convince_friendship_verify', [], 'I am sorry, my friend, but I need your help in this.', 'convince_friendship_go_on', []],

  [anyone|plyr, 'convince_friendship_verify', [], "If it will not please you, then I'll try something else.", 'lord_pretalk', []],

  [anyone, 'convince_friendship_go_on', [], 'All right then, {playername}, I will accept this for your sake. But remember, you owe me for this.', 'convince_accept', [
      (store_sub, ':var_0', 0, '$convince_relation_penalty'),
      (call_script, 'script_change_player_relation_with_troop', '$g_talk_troop', ':var_0'),
    ]],

  [anyone, 'convince_friendship', [
      (ge, '$g_talk_troop_relation', -5),
    ], "I don't think I owe you such a favor {playername}. I see no reason to accept this for you.", 'lord_pretalk', []],

  [anyone, 'convince_friendship', [], "Is this a joke? You've some nerve asking me for favours, {playername}, and let me assure you you'll get none.", 'lord_pretalk', []],

  [anyone, 'convince_persuade_begin', [
      (troop_get_slot, ':var_0', '$g_talk_troop', 26),
      (store_current_hours, ':var_1'),
      (store_add, ':var_2', ':var_0', 24),
      (gt, ':var_1', ':var_2'),
    ], 'Very well. Make your case.', 'convince_persuade_begin_2', []],

  [anyone|plyr, 'convince_persuade_begin_2', [], '[Attempt to persuade]', 'convince_persuade', [
      (try_begin),
        (store_random_in_range, ':var_0', 0, 100),
        (neg|ge, ':var_0', 30),
        (store_current_hours, ':var_1'),
        (troop_set_slot, '$g_talk_troop', 26, ':var_1'),
      (try_end),
      (store_skill_level, ':var_2', 'skl_persuasion', 'trp_player'),
      (store_add, ':var_3', ':var_2', 5),
      (store_random_in_range, ':var_4', 0, ':var_3'),
      (store_random_in_range, ':var_5', 0, ':var_3'),
      (store_add, ':var_0', ':var_4', ':var_5'),
      (assign, ':var_6', '$convince_value'),
      (convert_to_fixed_point, ':var_6'),
      (store_sqrt, ':var_6', ':var_6'),
      (convert_from_fixed_point, ':var_6'),
      (val_div, ':var_6', 10),
      (val_add, ':var_6', 4),
      (store_sub, '$persuasion_strength', ':var_0', ':var_6'),
      (val_mul, '$persuasion_strength', 20),
      (assign, reg5, '$persuasion_strength'),
      (val_sub, '$convince_value', '$persuasion_strength'),
      (quest_set_slot, '$g_convince_quest', 19, '$convince_value'),
      (str_store_troop_name, 50, '$g_talk_troop'),
      (troop_get_type, reg51, '$g_talk_troop'),
      (try_begin),
        (neg|ge, '$persuasion_strength', -30),
        (str_store_string, 5, 'str_persuasion_summary_very_bad'),
      (else_try),
        (neg|ge, '$persuasion_strength', -10),
        (str_store_string, 5, 'str_persuasion_summary_bad'),
      (else_try),
        (neg|ge, '$persuasion_strength', 10),
        (str_store_string, 5, 'str_persuasion_summary_average'),
      (else_try),
        (neg|ge, '$persuasion_strength', 30),
        (str_store_string, 5, 'str_persuasion_summary_good'),
      (else_try),
        (str_store_string, 5, 'str_persuasion_summary_very_good'),
      (try_end),
      (tutorial_box, '@{s5} (Persuasion strength: {reg5})', '@Persuasion Attempt'),
    ]],

  [anyone|plyr, 'convince_persuade_begin_2', [], 'Wait, perhaps there is another way to convince you.', 'convince_begin', []],

  [anyone, 'convince_persuade_begin', [], "By God's grace, {playername}! Haven't we talked enough already? I am tired of listening to you, and I do not want to hear any more of it right now.", 'lord_pretalk', []],

  [anyone, 'convince_persuade', [
      (neg|gt, '$convince_value', 0),
    ], "All right, all right. You have persuaded me to it. I'll go ahead with what you suggest.", 'convince_accept', []],

  [anyone, 'convince_persuade', [
      (gt, '$persuasion_strength', 5),
    ], "You've a point, {playername}, I'll admit that much. However I am not yet convinced I should do as you bid.", 'convince_options', []],

  [anyone, 'convince_persuade', [
      (gt, '$persuasion_strength', -5),
    ], "Enough, {playername}. You've a lot of arguments, but I find none of them truly convincing. I stand by what I said before.", 'convince_options', []],

  [anyone, 'convince_persuade', [], 'Truthfully, {playername}, I fail to see the virtue of your reasoning. What you ask for makes even less sense now than it did before.', 'convince_options', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 5),
      (eq, '$talk_context', 12),
      (str_store_party_name, 1, '$g_encountered_party'),
    ], 'I must congratulate you on your victory, my {lord/lady}. Welcome to {s1}. We, the housekeepers of this castle, are at your service.', 'siege_won_seneschal_1', []],

  [anyone|plyr, 'siege_won_seneschal_1', [], 'Are you the seneschal?', 'siege_won_seneschal_2', []],

  [anyone, 'siege_won_seneschal_2', [], 'Indeed I am, my {lord/lady}. I have always served the masters of {s1} to the best of my ability, whichever side they might be on. Thus you may count on my utmost loyalty for as long as you are the {lord/lady} of this place. Now, do you intend to keep me on as the seneschal? I promise you will not be disappointed.', 'siege_won_seneschal_3', []],

  [anyone|plyr, 'siege_won_seneschal_3', [], 'Very well, you may keep your post for the time being.', 'siege_won_seneschal_4', []],

  [anyone|plyr, 'siege_won_seneschal_3', [], 'You can stay, but I shall be keeping a close watch on you.', 'siege_won_seneschal_4', []],

  [anyone, 'siege_won_seneschal_4', [], 'Thank you, my {lord/lady}. If you do not mind my impudence, may I inquire as to what you wish to do with the castle?', 'siege_won_seneschal_5', []],

  [anyone|plyr, 'siege_won_seneschal_5', [], 'I will sell it to another lord.', 'siege_won_seneschal_6', []],

  [anyone|plyr, 'siege_won_seneschal_5', [], 'I intend to claim it for myself.', 'siege_won_seneschal_6', []],

  [anyone|plyr, 'siege_won_seneschal_5', [], "I haven't given it much thought. What are my options?", 'siege_won_seneschal_list_options', []],

  [anyone, 'siege_won_seneschal_list_options', [], 'According to our laws and traditions, you can do one of several things. First, you could station a garrison here to protect the castle from any immediate counterattacks, then request an audience with some wealthy lord and ask him to make you an offer. It would be worth a tidy sum, believe you me. If you do not wish to sell, then you will have to find yourself a liege lord and protector who would accept homage from you. Without a royal investiture and an army at your back, you would have a difficult time holding on to the castle. Both you and {s1} would become great big targets for any man with a few soldiers and a scrap of ambition. ', 'siege_won_seneschal_list_options_2', []],

  [anyone|plyr, 'siege_won_seneschal_list_options_2', [], "What do you mean, a liege lord and protector? I won this place by my own hand, I don't need anyone else!", 'siege_won_seneschal_list_options_3', []],

  [anyone, 'siege_won_seneschal_list_options_3', [], "Of course you don't, my {lord/lady}. However, no lord in the land will recognize your claim to the castle unless it is verified by royal decree. They would call {s1} an outlaw stronghold and take it from you at the earliest opportunity. Surely not even you could stand against a whole army.", 'siege_won_seneschal_list_options_4', []],

  [anyone|plyr, 'siege_won_seneschal_list_options_4', [], "Hmm. I'll give it some thought.", 'siege_won_seneschal_6', []],

  [anyone, 'siege_won_seneschal_6', [], 'I am very pleased to hear it, my {lord/lady}. I am only trying to serve you to the best of my ability. Now, if at any time you find you have further need of me, I will be in the great hall arranging a smooth handover of the castle to your forces. ', 'close_window', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 5),
      (eq, '$g_talk_troop_met', 0),
      (str_store_party_name, 1, '$g_encountered_party'),
    ], "Good day, {sir/madam}. I do nott believe I've seen you here before. Let me extend my welcome to you as the seneschal of {s1}.", 'seneschal_intro_1', []],

  [anyone|plyr, 'seneschal_intro_1', [], 'A pleasure to meet you, {s65}.', 'seneschal_intro_1a', []],

  [anyone, 'seneschal_intro_1a', [], 'How can I help you?', 'seneschal_talk', []],

  [anyone|plyr, 'seneschal_intro_1', [], 'What exactly do you do here?', 'seneschal_intro_1b', []],

  [anyone, 'seneschal_intro_1b', [], "Ah, a seneschal's duties are many, good {sire/woman}. For example, I collect the rents from my lord's estates, I manage the castle's storerooms, I deal with the local peasantry, I take care of castle staff, I arrange supplies for the garrison... All mundane matters on this fief are my responsibility, on behalf of my lord. Everything except commanding the soldiers themselves.", 'seneschal_talk', []],

  [anyone, 'start', [
      (troop_slot_eq, '$g_talk_troop', 2, 5),
    ], 'Good day, {sir/madam}.', 'seneschal_talk', []],

  [anyone, 'seneschal_pretalk', [], 'Anything else?', 'seneschal_talk', []],

  [anyone|plyr, 'seneschal_talk', [
      (store_relation, ':var_0', 'fac_player_supporters_faction', '$g_encountered_party_faction'),
      (ge, ':var_0', 0),
    ], 'I would like to ask you a question...', 'seneschal_ask_something', []],

  [anyone|plyr, 'seneschal_talk', [
      (store_relation, ':var_0', 'fac_player_supporters_faction', '$g_encountered_party_faction'),
      (ge, ':var_0', 0),
    ], 'I wish to know more about someone...', 'seneschal_ask_about_someone', []],

  [anyone, 'seneschal_ask_about_someone', [], 'Perhaps I may be able to help. Whom did you have in mind?', 'seneschal_ask_about_someone_2', []],

  [81919, 'seneschal_ask_about_someone_2', [
      (store_repeat_object, ':var_0'),
      (is_between, ':var_0', 'trp_kingdom_1_lord', 'trp_heroes_end'),
      (store_troop_faction, ':var_1', ':var_0'),
      (eq, '$g_encountered_party_faction', ':var_1'),
      (str_store_troop_name, 1, ':var_0'),
    ], '{s1}', 'seneschal_ask_about_someone_3', [
      (store_repeat_object, '$hero_requested_to_learn_relations'),
    ]],

  [anyone|plyr, 'seneschal_ask_about_someone_2', [], 'Never mind.', 'seneschal_pretalk', []],

  [anyone, 'seneschal_ask_about_someone_3', [
      (call_script, 'script_troop_write_family_relations_to_s1', '$hero_requested_to_learn_relations'),
      (call_script, 'script_troop_write_owned_centers_to_s2', '$hero_requested_to_learn_relations'),
    ], '{s2}{s1}', 'seneschal_ask_about_someone_4', [
      (add_troop_note_from_dialog, '$hero_requested_to_learn_relations', 2),
    ]],

  [anyone, 'seneschal_ask_about_someone_relation', [
      (call_script, 'script_troop_count_number_of_enemy_troops', '$hero_requested_to_learn_relations'),
      (assign, ':var_0', reg0),
      (try_begin),
        (gt, ':var_0', 1),
        (try_for_range, ':var_1', 1, ':var_0'),
          (store_add, ':var_2', 40, ':var_1'),
          (troop_get_slot, ':var_3', '$hero_requested_to_learn_relations', ':var_2'),
          (str_store_troop_name_link, 50, ':var_3'),
          (try_begin),
            (eq, ':var_1', 1),
            (troop_get_slot, ':var_3', '$hero_requested_to_learn_relations', 40),
            (str_store_troop_name_link, 51, ':var_3'),
            (str_store_string, 51, 'str_s50_and_s51'),
          (else_try),
            (str_store_string, 51, 'str_s50_comma_s51'),
          (try_end),
        (try_end),
      (else_try),
        (eq, ':var_0', 1),
        (troop_get_slot, ':var_3', '$hero_requested_to_learn_relations', 40),
        (str_store_troop_name_link, 51, ':var_3'),
      (else_try),
        (str_store_string, 51, 'str_noone'),
      (try_end),
      (troop_get_type, reg1, '$hero_requested_to_learn_relations'),
    ], '{reg1?She:He} hates {s51}.', 'seneschal_ask_about_someone_4', [
      (add_troop_note_from_dialog, '$hero_requested_to_learn_relations', 3),
    ]],

  [anyone|plyr, 'seneschal_ask_about_someone_4', [], 'Where does {s1} stand with others?.', 'seneschal_ask_about_someone_relation', []],

  [anyone|plyr, 'seneschal_ask_about_someone_4', [], 'My thanks, that was helpful.', 'seneschal_pretalk', []],

  [anyone|plyr, 'seneschal_talk', [], 'I must take my leave of you now. Farewell.', 'close_window', []],

  [anyone, 'seneschal_ask_something', [], "I'll do what I can to help, of course. What did you wish to ask?", 'seneschal_ask_something_2', []],

  [anyone|plyr, 'seneschal_ask_something_2', [], 'Perhaps you know where to find someone...', 'seneschal_ask_location', []],

  [anyone, 'seneschal_ask_location', [], 'Well, a man in my position does hear a lot of things. Of whom were you thinking?', 'seneschal_ask_location_2', []],

  [81919, 'seneschal_ask_location_2', [
      (store_repeat_object, ':var_0'),
      (is_between, ':var_0', 'trp_kingdom_1_lord', 'trp_heroes_end'),
      (store_troop_faction, ':var_1', ':var_0'),
      (eq, '$g_encountered_party_faction', ':var_1'),
      (str_store_troop_name, 1, ':var_0'),
    ], '{s1}', 'seneschal_ask_location_3', [
      (store_repeat_object, '$hero_requested_to_learn_location'),
    ]],

  [anyone|plyr, 'seneschal_ask_location_2', [], 'Never mind.', 'seneschal_pretalk', []],

  [anyone, 'seneschal_ask_location_3', [
      (call_script, 'script_get_information_about_troops_position', '$hero_requested_to_learn_location', 0),
    ], '{s1}', 'seneschal_pretalk', []],

  [anyone, 'start', [
      (eq, '$caravan_escort_state', 1),
      (eq, '$g_encountered_party', '$caravan_escort_party_id'),
      (neg|gt, '$talk_context', 2),
      (store_distance_to_party_from_party, reg0, '$caravan_escort_destination_town', '$caravan_escort_party_id'),
      (neg|ge, reg0, 5),
      (str_store_party_name, 3, '$caravan_escort_destination_town'),
      (assign, reg3, '$caravan_escort_agreed_reward'),
    ], "There! I can see the walls of {s3} in the distance. We've made it safely. Here, take this purse of {reg3} yen, as I promised. I hope we can travel together again someday.", 'close_window', [
      (assign, '$caravan_escort_state', 0),
      (call_script, 'script_troop_add_gold', 'trp_player', '$caravan_escort_agreed_reward'),
      (assign, reg4, '$caravan_escort_agreed_reward'),
      (val_mul, reg4, 1),
      (add_xp_as_reward, reg4),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'start', [
      (eq, '$caravan_escort_state', 1),
      (eq, '$g_encountered_party', '$caravan_escort_party_id'),
      (eq, '$talk_context', 2),
    ], "We've made it this far... Is everything clear up ahead?", 'talk_caravan_escort', []],

  [anyone|plyr, 'talk_caravan_escort', [], 'There might be bandits nearby. Stay close.', 'talk_caravan_escort_2a', []],

  [anyone, 'talk_caravan_escort_2a', [], "Trust me, {playername}, we're already staying as close to you as we can. Lead the way.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'talk_caravan_escort', [], 'No sign of trouble, we can breathe easy.', 'talk_caravan_escort_2b', []],

  [anyone, 'talk_caravan_escort_2b', [], "I'll breathe easy when we reach {s1} and not a moment sooner. Let's keep moving.", 'close_window', [
      (str_store_party_name, 1, '$caravan_escort_destination_town'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (eq, '$g_encountered_party_type', 11),
      (party_slot_ge, '$g_encountered_party', 52, '$g_current_hours'),
    ], 'What do you want? We paid our toll to you less than three days ago.', 'merchant_talk', []],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (eq, '$g_encountered_party_type', 11),
      (ge, '$g_encountered_party_relation', 0),
    ], 'Hail, friend.', 'merchant_talk', []],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (eq, '$g_encountered_party_type', 11),
      (neg|ge, '$g_encountered_party_relation', 0),
      (eq, '$g_encountered_party_faction', 'fac_merchants'),
    ], "What do you want? We are but simple merchants, we've no quarrel with you, so leave us alone.", 'merchant_talk', []],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (eq, '$g_encountered_party_type', 11),
      (neg|ge, '$g_encountered_party_relation', 0),
      (faction_get_slot, ':var_0', '$g_encountered_party_faction', 10),
      (str_store_troop_name, 9, ':var_0'),
    ], 'Be warned, knave! This caravan is under the protection of {s9}. Step out of our way or you will face his fury!', 'merchant_talk', []],

  [anyone, 'start', [
      (party_slot_eq, '$g_encountered_party', 0, 11),
      (this_or_next|eq, '$talk_context', 2),
      (eq, '$talk_context', 0),
    ], 'Yes? What do you want?', 'merchant_talk', []],

  [anyone, 'merchant_pretalk', [], 'Anything else?', 'merchant_talk', []],

  [anyone|plyr, 'merchant_talk', [
      (neg|gt, '$talk_context', 2),
      (check_quest_active, 'qst_raid_caravan_to_start_war'),
      (neg|check_quest_concluded, 'qst_raid_caravan_to_start_war'),
      (quest_slot_eq, 'qst_raid_caravan_to_start_war', 3, '$g_encountered_party_faction'),
      (str_store_faction_name, 17, '$players_kingdom'),
    ], 'You are trespassing in {s17} territory. I am confiscating this caravan and all its goods!', 'caravan_start_war_quest_1', []],

  [anyone, 'caravan_start_war_quest_1', [
      (str_store_faction_name, 17, '$players_kingdom'),
    ], 'What? What nonsense is this? We are nowhere near your territory, {mate/wench}, and moreover we have a peace treaty with {s17}!', 'caravan_start_war_quest_2', []],

  [anyone|plyr, 'caravan_start_war_quest_2', [], "We'll see about that! Defend yourselves!", 'merchant_attack', []],

  [anyone|plyr, 'caravan_start_war_quest_2', [], "Never mind, 'twas but a joke. Farewell.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'merchant_talk', [
      (neg|gt, '$talk_context', 2),
      (eq, '$g_encountered_party_faction', '$players_kingdom'),
    ], 'I have an offer for you.', 'merchant_talk_offer', []],

  [anyone, 'merchant_talk_offer', [], 'What is it?', 'merchant_talk_offer_2', []],

  [anyone|plyr, 'merchant_talk_offer_2', [
      (eq, '$talk_context', 2),
      (eq, '$g_encountered_party_faction', '$players_kingdom'),
    ], 'I can escort you to your destination for a price.', 'caravan_offer_protection', []],

  [anyone|plyr, 'merchant_talk_offer_2', [], 'Nothing. Forget it', 'merchant_pretalk', []],

  [anyone|plyr, 'merchant_talk', [
      (eq, '$talk_context', 2),
      (neg|party_slot_ge, '$g_encountered_party', 52, '$g_current_hours'),
    ], 'I demand something from you!', 'merchant_demand', []],

  [anyone, 'merchant_demand', [
      (eq, '$talk_context', 2),
    ], 'What do you want?', 'merchant_demand_2', []],

  [anyone|plyr, 'merchant_demand_2', [
      (neg|eq, '$g_encountered_party_faction', '$players_kingdom'),
    ], 'There is a toll for free passage here!', 'merchant_demand_toll', []],

  [anyone, 'merchant_demand_toll', [
      (gt, '$g_strength_ratio', 70),
      (store_div, reg6, '$g_ally_strength', 2),
      (val_add, reg6, 40),
      (assign, '$temp', reg6),
    ], "Please, I don't want any trouble. I can give you {reg6} yen, just let us go.", 'merchant_demand_toll_2', []],

  [anyone, 'merchant_demand_toll', [
      (store_div, reg6, '$g_ally_strength', 4),
      (val_add, reg6, 10),
      (assign, '$temp', reg6),
    ], "I don't want any trouble. I can give you {reg6} yen if you'll let us go.", 'merchant_demand_toll_2', []],

  [anyone|plyr, 'merchant_demand_toll_2', [], 'Agreed, hand it over and you may go in peace.', 'merchant_demand_toll_accept', []],

  [anyone, 'merchant_demand_toll_accept', [
      (assign, reg6, '$temp'),
    ], "Very well then. Here's {reg6} yen. ", 'close_window', [
      (assign, '$g_leave_encounter', 1),
      (call_script, 'script_troop_add_gold', 'trp_player', '$temp'),
      (store_add, ':var_0', '$g_current_hours', 72),
      (party_set_slot, '$g_encountered_party', 52, ':var_0'),
      (try_begin),
        (ge, '$g_encountered_party_relation', -5),
        (store_relation, ':var_1', '$g_encountered_party_faction', 'fac_player_supporters_faction'),
        (try_begin),
          (gt, ':var_1', 0),
          (val_sub, ':var_1', 1),
        (try_end),
        (val_sub, ':var_1', 1),
        (call_script, 'script_set_player_relation_with_faction', '$g_encountered_party_faction', ':var_1'),
      (try_end),
      (call_script, 'script_add_log_entry', 3, 'trp_player', -1, -1, '$g_encountered_party_faction'),
      (assign, reg6, '$temp'),
    ]],

  [anyone|plyr, 'merchant_demand_toll_2', [], "I changed my mind, I can't take your money.", 'merchant_pretalk', []],

  [anyone|plyr, 'merchant_demand_toll_2', [], 'No, I want everything you have! [Attack]', 'merchant_attack', []],

  [anyone|plyr, 'merchant_demand_2', [
      (neg|eq, '$g_encountered_party_faction', '$players_kingdom'),
    ], 'Hand over your gold and valuables now!', 'merchant_attack_begin', []],

  [anyone|plyr, 'merchant_demand_2', [], 'Nothing. Forget it.', 'merchant_pretalk', []],

  [anyone, 'merchant_attack_begin', [], 'Are you robbing us?', 'merchant_attack_verify', []],

  [anyone|plyr, 'merchant_attack_verify', [], 'Robbing you? No, no! It was a joke.', 'merchant_attack_verify_norob', []],

  [anyone, 'merchant_attack_verify_norob', [], "God, don't joke about that, {lad/lass}. For a moment I thought we were in real trouble.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'merchant_attack_verify', [], "Of course I'm robbing you. Now hand over your goods.", 'merchant_attack', []],

  [anyone, 'merchant_attack', [], "Damn you, you won't get anything from us without a fight!", 'close_window', [
      (store_relation, ':var_0', '$g_encountered_party_faction', 'fac_player_supporters_faction'),
      (try_begin),
        (gt, ':var_0', 0),
        (val_sub, ':var_0', 10),
      (try_end),
      (val_sub, ':var_0', 5),
      (call_script, 'script_set_player_relation_with_faction', '$g_encountered_party_faction', ':var_0'),
      (call_script, 'script_add_log_entry', 3, 'trp_player', -1, -1, '$g_encountered_party_faction'),
    ]],

  [anyone, 'caravan_offer_protection', [], 'These roads are dangerous indeed. One can never have enough protection.', 'caravan_offer_protection_2', [
      (get_party_ai_object, ':var_0', '$g_encountered_party'),
      (store_distance_to_party_from_party, '$caravan_distance_to_target', ':var_0', '$g_encountered_party'),
      (assign, '$caravan_escort_offer', '$caravan_distance_to_target'),
      (val_sub, '$caravan_escort_offer', 10),
      (call_script, 'script_party_calculate_strength', 'p_main_party', 0),
      (assign, ':var_1', reg0),
      (val_min, ':var_1', 200),
      (val_add, ':var_1', 20),
      (val_mul, '$caravan_escort_offer', ':var_1'),
      (val_div, '$caravan_escort_offer', 50),
      (val_max, '$caravan_escort_offer', 5),
    ]],

  [anyone, 'caravan_offer_protection_2', [
      (neg|ge, '$caravan_distance_to_target', 10),
    ], "An escort? We're almost there already! Thank you for the offer, though.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'caravan_offer_protection_2', [
      (get_party_ai_object, ':var_0', '$g_encountered_party'),
      (str_store_party_name, 1, ':var_0'),
      (assign, reg2, '$caravan_escort_offer'),
    ], 'We are heading to {s1}. I will pay you {reg2} yen if you escort us there.', 'caravan_offer_protection_3', []],

  [anyone|plyr, 'caravan_offer_protection_3', [], 'Agreed.', 'caravan_offer_protection_4', []],

  [anyone, 'caravan_offer_protection_4', [], "I want you to stay close to us along the way. We'll need your help if we get ambushed by bandits.", 'caravan_offer_protection_5', []],

  [anyone|plyr, 'caravan_offer_protection_5', [], "Don't worry, you can trust me.", 'caravan_offer_protection_6', []],

  [anyone, 'caravan_offer_protection_6', [
      (get_party_ai_object, ':var_0', '$g_encountered_party'),
      (str_store_party_name, 1, ':var_0'),
    ], "Good. Come and collect your money when we're within sight of {s1}. For now, let's just get underway.", 'close_window', [
      (get_party_ai_object, ':var_0', '$g_encountered_party'),
      (assign, '$caravan_escort_destination_town', ':var_0'),
      (assign, '$caravan_escort_party_id', '$g_encountered_party'),
      (assign, '$caravan_escort_agreed_reward', '$caravan_escort_offer'),
      (assign, '$caravan_escort_state', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'caravan_offer_protection_3', [], 'Forget it.', 'caravan_offer_protection_4b', []],

  [anyone, 'caravan_offer_protection_4b', [], 'Perhaps another time, then.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'merchant_talk', [
      (eq, '$talk_context', 2),
      (neg|ge, '$g_talk_troop_faction_relation', 0),
    ], 'Not so fast. First, hand over all your goods and money.', 'talk_caravan_enemy_2', []],

  [anyone, 'talk_caravan_enemy_2', [], 'Never. It is our duty to protect these goods. You shall have to fight us, brigand!', 'close_window', [
      (store_relation, ':var_0', '$g_encountered_party_faction', 'fac_player_supporters_faction'),
      (val_min, ':var_0', 0),
      (val_sub, ':var_0', 4),
      (call_script, 'script_set_player_relation_with_faction', '$g_encountered_party_faction', ':var_0'),
      (call_script, 'script_add_log_entry', 3, 'trp_player', -1, -1, '$g_encountered_party_faction'),
    ]],

  [anyone|plyr, 'merchant_talk', [], '[Leave]', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (faction_slot_eq, '$g_encountered_party_faction', 51, '$g_talk_troop'),
      (this_or_next|eq, '$g_encountered_party_faction', 'fac_player_supporters_faction'),
      (party_slot_eq, '$g_encountered_party', 7, 'trp_player'),
    ], 'Awright, my {lord/lady}. Will you be visiting the hostages (ANSWER NO!)?', 'prison_guard_players', []],

  [anyone|plyr, 'prison_guard_players', [], 'Yes. BECAUSE I AM THICK AS SHIT.', 'close_window', [
      (call_script, 'script_enter_dungeon', '$current_town', 'mt_visit_town_castle'),
    ]],

  [anyone|plyr, 'prison_guard_players', [], "No.  I'm awesome.", 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (faction_slot_eq, '$g_encountered_party_faction', 51, '$g_talk_troop'),
    ], 'Eh? Whit?', 'prison_guard_talk', []],

  [anyone|plyr, 'prison_guard_talk', [], 'Have you got any hostages?', 'prison_guard_ask_prisoners', []],

  [anyone|plyr, 'prison_guard_talk', [], "I want to talk to a hostage... (NO, YOU DON'T).", 'prison_guard_visit_prison', []],

  [anyone, 'prison_guard_ask_prisoners', [], 'At the mo, {s51} {reg1?are:is} is held hostage here.', 'prison_guard_talk', [
      (party_clear, 'p_temp_party'),
      (assign, ':var_0', 0),
      (party_get_num_prisoner_stacks, ':var_1', '$g_encountered_party'),
      (try_for_range, ':var_2', 0, ':var_1'),
        (party_prisoner_stack_get_troop_id, ':var_3', '$g_encountered_party', ':var_2'),
        (troop_is_hero, ':var_3'),
        (party_add_members, 'p_temp_party', ':var_3', 1),
        (val_add, ':var_0', 1),
      (try_end),
      (call_script, 'script_print_party_members', 'p_temp_party'),
      (try_begin),
        (gt, ':var_0', 1),
        (assign, reg1, 1),
      (else_try),
        (assign, reg1, 0),
      (try_end),
    ]],

  [anyone, 'prison_guard_visit_prison', [
      (this_or_next|faction_slot_eq, '$g_encountered_party_faction', 7, 'trp_player'),
      (this_or_next|party_slot_eq, '$g_encountered_party', 7, 'trp_player'),
      (eq, '$g_encountered_party_faction', '$players_kingdom'),
    ], 'Whatever, {sir/madam}. In ye go.', 'close_window', [
      (call_script, 'script_enter_dungeon', '$current_town', 'mt_visit_town_castle'),
    ]],

  [anyone, 'prison_guard_visit_prison', [], 'The Boss says nobody talks to the hostages.', 'prison_guard_visit_prison_2', []],

  [anyone|plyr, 'prison_guard_visit_prison_2', [], "All right then. I'll try that.", 'close_window', []],

  [anyone|plyr, 'prison_guard_visit_prison_2', [], "Come on now, big boy. I thought you were the Boss here. You've got such lovely muscles...", 'prison_guard_visit_prison_3', []],

  [anyone, 'prison_guard_visit_prison_3', [], "He-heh. You're making me nervous, ya freak. Still, no one talks to the hostages.", 'prison_guard_visit_prison_4', []],

  [anyone|plyr, 'prison_guard_visit_prison_4', [], "Ach, whatever. I'm off then.", 'close_window', []],

  [anyone|plyr, 'prison_guard_visit_prison_4', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', 100),
    ], "I found a purse on an unconcious grandma in that alley o'er there. Just lying there, in her handbag. Stroke of luck - it's got a bank card and statements in it. It's yours if you let me see the hostages.", 'prison_guard_visit_prison_5', []],

  [anyone, 'prison_guard_visit_prison_5', [], "My goodness, you ARE fortunate. How clever of you not to just leave it lying there, where some thug or mugger could steal it from the poor old dear! But seriously DON'T GO IN, BECAUSE PRISON'S AREN'T PHYSICAL SCENES IN THIS MOD.", 'close_window', [
      (troop_remove_gold, 'trp_player', 100),
      (call_script, 'script_enter_dungeon', '$current_town', 'mt_visit_town_castle'),
    ]],

  [anyone|plyr, 'prison_guard_talk', [], 'Mmmph. Fuck it, then.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (faction_slot_eq, '$g_encountered_party_faction', 52, '$g_talk_troop'),
      (this_or_next|eq, '$g_encountered_party_faction', 'fac_player_supporters_faction'),
      (party_slot_eq, '$g_encountered_party', 7, 'trp_player'),
    ], 'Anything I can do ye for?', 'castle_guard_players', []],

  [anyone|plyr, 'castle_guard_players', [], "Open the door. I'll go in.", 'close_window', [
      (call_script, 'script_enter_court', '$current_town'),
    ]],

  [anyone|plyr, 'castle_guard_players', [], 'Never mind.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (faction_slot_eq, '$g_encountered_party_faction', 52, '$g_talk_troop'),
      (eq, '$sneaked_into_town', 1),
      (gt, '$g_time_since_last_talk', 0),
    ], 'Get out of my sight, beggar! You stink!', 'castle_guard_sneaked_intro_1', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (faction_slot_eq, '$g_encountered_party_faction', 52, '$g_talk_troop'),
      (eq, '$sneaked_into_town', 1),
    ], 'Get lost before I lose my temper you vile beggar!', 'close_window', []],

  [anyone|plyr, 'castle_guard_sneaked_intro_1', [], 'I want to enter the hall and speak to the lord.', 'castle_guard_sneaked_intro_2', []],

  [anyone|plyr, 'castle_guard_sneaked_intro_1', [], '[Leave]', 'close_window', []],

  [anyone, 'castle_guard_sneaked_intro_2', [], "Are you out of your mind, {man/woman}? Beggars are not allowed into the hall. Now get lost or I'll beat you bloody.", 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (faction_slot_eq, '$g_encountered_party_faction', 52, '$g_talk_troop'),
    ], 'What do you want?', 'castle_guard_intro_1', []],

  [anyone|plyr, 'castle_guard_intro_1', [], "I want to talk to the Boss, not his fuckin' doorman.", 'castle_guard_intro_2', []],

  [anyone|plyr, 'castle_guard_intro_1', [], 'Never mind.', 'close_window', []],

  [anyone, 'castle_guard_intro_2', [], 'You can go in if you leave your weapons with me. No one is allowed to carry when the Boss is nearby.', 'castle_guard_intro_2', []],

  [anyone|plyr, 'castle_guard_intro_2', [], "Awright, here, take my weapons. Shove them up yer arse, if it'll put a smile on yer face.", 'close_window', [
      (call_script, 'script_enter_court', '$current_town'),
    ]],

  [anyone|plyr, 'castle_guard_intro_2', [], "No, mate. I don't walk around naked, and I don't walk around withoot ma blade.", 'castle_guard_intro_2b', []],

  [anyone, 'castle_guard_intro_2b', [], "Then you can't go in. Unless, of course, you walk right past me and go in.  Then you'll be in.  And I won't even notice or move, oddly enough.", 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 3),
    ], 'What do you want?', 'castle_gate_guard_talk', []],

  [anyone, 'castle_gate_guard_pretalk', [], 'Yes?', 'castle_gate_guard_talk', []],

  [anyone|plyr, 'castle_gate_guard_talk', [
      (ge, '$g_encountered_party_relation', 0),
    ], 'We need shelter for the night. Will you let us in?', 'castle_gate_open', []],

  [anyone|plyr, 'castle_gate_guard_talk', [
      (party_slot_ge, '$g_encountered_party', 7, 1),
    ], 'I want to speak with the lord of the castle.', 'request_meeting_castle_lord', []],

  [anyone|plyr, 'castle_gate_guard_talk', [], 'I want to speak with somebody inside.', 'request_meeting_other', []],

  [anyone|plyr, 'castle_gate_guard_talk', [], '[Leave]', 'close_window', []],

  [anyone, 'request_meeting_castle_lord', [
      (party_get_slot, ':var_0', '$g_encountered_party', 7),
      (call_script, 'script_get_troop_attached_party', ':var_0'),
      (eq, '$g_encountered_party', reg0),
      (str_store_troop_name, 2, ':var_0'),
      (assign, '$lord_requested_to_talk_to', ':var_0'),
    ], 'Wait here. {s2} will see you.', 'close_window', []],

  [anyone, 'request_meeting_castle_lord', [], "Nobody's in right now.", 'castle_gate_guard_pretalk', []],

  [anyone, 'request_meeting_other', [], 'Who is that?', 'request_meeting_3', []],

  [81919, 'request_meeting_3', [
      (store_repeat_object, ':var_0'),
      (troop_is_hero, ':var_0'),
      (troop_slot_eq, ':var_0', 2, 2),
      (call_script, 'script_get_troop_attached_party', ':var_0'),
      (eq, '$g_encountered_party', reg0),
      (str_store_troop_name, 3, ':var_0'),
    ], '{s3}', 'request_meeting_4', [
      (store_repeat_object, '$lord_requested_to_talk_to'),
    ]],

  [anyone|plyr, 'request_meeting_3', [], 'Never mind.', 'close_window', [
      (assign, '$lord_requested_to_talk_to', 0),
    ]],

  [anyone, 'request_meeting_4', [], "Wait here. I'll talk to him.", 'request_meeting_5', []],

  [anyone|plyr, 'request_meeting_5', [], "Make it quick, I'm bustin' for a dump...", 'request_meeting_6', []],

  [anyone, 'request_meeting_6', [
      (call_script, 'script_troop_get_player_relation', '$lord_requested_to_talk_to'),
      (assign, ':var_0', reg0),
      (gt, ':var_0', -20),
    ], 'All right. {s2} will talk to you now.', 'close_window', [
      (str_store_troop_name, 2, '$lord_requested_to_talk_to'),
    ]],

  [anyone, 'request_meeting_6', [
      (str_store_troop_name, 2, '$lord_requested_to_talk_to'),
    ], "{s2} says you should fuck off. He's got a hangover.", 'close_window', []],

  [anyone, 'castle_gate_open', [
      (party_get_slot, ':var_0', '$g_encountered_party', 7),
      (call_script, 'script_get_troop_attached_party', ':var_0'),
      (eq, '$g_encountered_party', reg0),
      (ge, '$g_encountered_party_relation', 0),
      (call_script, 'script_troop_get_player_relation', ':var_0'),
      (assign, ':var_1', reg0),
      (ge, ':var_1', 5),
      (str_store_troop_name, 2, ':var_0'),
    ], 'My lord {s2} will be happy to see you {sir/madam}. Come on in. I am opening the gates for you.', 'close_window', [
      (assign, '$g_permitted_to_center', 1),
    ]],

  [anyone, 'castle_gate_open', [
      (party_get_slot, ':var_0', '$g_encountered_party', 7),
      (call_script, 'script_get_troop_attached_party', ':var_0'),
      (neg|eq, '$g_encountered_party', reg0),
      (ge, '$g_encountered_party_relation', 0),
      (call_script, 'script_troop_get_player_relation', ':var_0'),
      (assign, ':var_1', reg0),
      (ge, ':var_1', 5),
      (str_store_troop_name, 2, ':var_0'),
    ], 'My lord {s2} is not in the castle now. But I think he would approve of you taking shelter here. Come on in. I am opening the gates for you.', 'close_window', [
      (assign, '$g_permitted_to_center', 1),
    ]],

  [anyone, 'castle_gate_open', [
      (party_get_slot, ':var_0', '$g_encountered_party', 7),
      (call_script, 'script_troop_get_player_relation', ':var_0'),
      (assign, ':var_1', reg0),
      (ge, ':var_1', -2),
    ], 'Come on in. I am opening the gates for you.', 'close_window', [
      (assign, '$g_permitted_to_center', 1),
    ]],

  [anyone, 'castle_gate_open', [
      (party_get_slot, ':var_0', '$g_encountered_party', 7),
      (call_script, 'script_troop_get_player_relation', ':var_0'),
      (assign, ':var_1', reg0),
      (ge, ':var_1', -19),
      (str_store_troop_name, 2, ':var_0'),
    ], 'Come on in. But make sure your men behave sensibly within the walls. My lord {s2} does not want trouble here.', 'close_window', [
      (assign, '$g_permitted_to_center', 1),
    ]],

  [anyone, 'castle_gate_open', [
      (party_get_slot, ':var_0', '$g_encountered_party', 7),
      (str_store_troop_name, 2, ':var_0'),
    ], 'My lord {s2} does not want you here. Begone now.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 5),
    ], 'You have come just in time. Let us join our forces now and teach our enemy a lesson.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 6),
    ], 'You are making a big mistake by fighting against us.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
      (eq, '$g_talk_troop_met', 0),
      (ge, '$g_talk_troop_relation', 17),
    ], "I don't think we have met properly my friend. You just saved my life out there, and I still don't know your name...", 'ally_thanks_meet', []],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
      (eq, '$g_talk_troop_met', 0),
      (ge, '$g_talk_troop_relation', 5),
    ], 'Your help was most welcome stranger. My name is {s1}. Can I learn yours?', 'ally_thanks_meet', []],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
      (eq, '$g_talk_troop_met', 0),
      (ge, '$g_talk_troop_relation', 0),
      (str_store_troop_name, 1, '$g_talk_troop'),
    ], "Thanks for your help, stranger. We haven't met properly yet, have we? What is your name?", 'ally_thanks_meet', []],

  [anyone|plyr, 'ally_thanks_meet', [], 'My name is {playername}.', 'ally_thanks_meet_2', []],

  [anyone, 'ally_thanks_meet_2', [
      (ge, '$g_talk_troop_relation', 15),
      (str_store_troop_name, 1, '$g_talk_troop'),
    ], 'Well met indeed {playername}. My name is {s1} and I am forever in your debt. If there is ever anything I can help you with, just let me know...', 'close_window', []],

  [anyone, 'ally_thanks_meet_2', [
      (ge, '$g_talk_troop_relation', 5),
    ], 'Well met {playername}. I am in your debt for what you just did. I hope one day I will find a way to repay it.', 'close_window', []],

  [anyone, 'ally_thanks_meet_2', [], 'Well met {playername}. I am {s1}. Thanks for your help and I hope we meet again.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
      (ge, '$g_talk_troop_relation', 30),
      (ge, '$g_relation_boost', 10),
    ], 'Again you save our necks, {playername}! Truly, you are the best of friends. {s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_battle_won_default'),
      (try_begin),
        (party_stack_get_troop_id, ':var_0', 'p_encountered_party_backup', 0),
        (is_between, ':var_0', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (call_script, 'script_add_log_entry', 17, 'trp_player', -1, ':var_0', -1),
      (try_end),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
      (ge, '$g_talk_troop_relation', 20),
      (ge, '$g_relation_boost', 5),
    ], 'You arrived just in the nick of time! {playername}. You have my deepest thanks! {s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_battle_won_default'),
      (try_begin),
        (party_stack_get_troop_id, ':var_0', 'p_encountered_party_backup', 0),
        (is_between, ':var_0', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (call_script, 'script_add_log_entry', 17, 'trp_player', -1, ':var_0', -1),
      (try_end),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
      (ge, '$g_talk_troop_relation', 0),
      (ge, '$g_relation_boost', 3),
    ], 'You turned up just in time, {playername}. I will not forget your help. {s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_battle_won_default'),
      (try_begin),
        (party_stack_get_troop_id, ':var_0', 'p_encountered_party_backup', 0),
        (is_between, ':var_0', 'trp_kingdom_1_lord', 'trp_knight_1_1_wife'),
        (call_script, 'script_add_log_entry', 17, 'trp_player', -1, ':var_0', -1),
      (try_end),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
      (ge, '$g_talk_troop_relation', -5),
    ], 'Good to see you here, {playername}. {s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_battle_won_default'),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
      (ge, '$g_relation_boost', 4),
    ], '{s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_battle_won_grudging_default'),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (troop_is_hero, '$g_talk_troop'),
    ], '{s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_battle_won_unfriendly_default'),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (ge, '$g_relation_boost', 10),
      (party_get_num_companions, reg1, '$g_encountered_party'),
      (val_sub, reg1, 1),
    ], 'Thank you for your help {sir/madam}. You saved {reg1?our lives:my life} out there.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
      (ge, '$g_relation_boost', 5),
    ], "Thank you for your help {sir/madam}. Things didn't look very well for us but then you came up and everything changed.", 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 13),
    ], 'Thank you for your help, {sir/madam}. It was fortunate to have you nearby.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 8),
      (store_conversation_troop, ':var_0'),
      (eq, ':var_0', 'trp_kidnapped_girl'),
    ], 'Oh {sir/madam}. Thank you so much for rescuing me. Will you take me to my family now?', 'kidnapped_girl_liberated_battle', []],

  [anyone, 'start', [
      (eq, '$talk_context', 8),
    ], 'I am in your debt for freeing me friend.', 'freed_hero_answer', []],

  [anyone|plyr, 'freed_hero_answer', [], "You're not going anywhere. You'll be my prisoner now!", 'freed_hero_answer_1', [
      (store_conversation_troop, ':var_0'),
      (party_add_prisoners, 'p_main_party', ':var_0', 1),
    ]],

  [anyone, 'freed_hero_answer_1', [], 'Alas. Will my luck never change?', 'close_window', []],

  [anyone|plyr, 'freed_hero_answer', [], "You're free to go, {s65}.", 'freed_hero_answer_2', []],

  [anyone, 'freed_hero_answer_2', [], "Thank you, good {sire/lady}. I never forget someone who's done me a good turn.", 'close_window', []],

  [anyone|plyr, 'freed_hero_answer', [], 'Would you like to join me?', 'freed_hero_answer_3', []],

  [anyone, 'freed_hero_answer_3', [
      (store_random_in_range, ':var_0', 0, 2),
      (eq, ':var_0', 0),
    ], 'All right I will join you.', 'close_window', [
      (store_conversation_troop, ':var_0'),
      (party_add_members, 'p_main_party', ':var_0', 1),
    ]],

  [anyone, 'freed_hero_answer_3', [], 'No, I want to go on my own.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 9),
    ], "You won't get the last laugh. My Mum will soon wash out these shit stains from my trackies!", 'defeat_hero_answer', []],

  [anyone|plyr, 'defeat_hero_answer', [], 'You are my wife now.', 'defeat_hero_answer_1', [
      (party_add_prisoners, 'p_main_party', '$g_talk_troop', 1),
      (troop_set_slot, '$g_talk_troop', 8, 'p_main_party'),
      (call_script, 'script_event_hero_taken_prisoner_by_player', '$g_talk_troop'),
    ]],

  [anyone, 'defeat_hero_answer_1', [], 'Damn you. You will regret this.', 'close_window', []],

  [anyone|plyr, 'defeat_hero_answer', [], "You're free to go this time, but don't cross my path again.", 'defeat_hero_answer_2', []],

  [anyone, 'defeat_hero_answer_2', [], 'We will meet again.', 'close_window', []],

  [trp_local_merchant, 'start', [], "Mercy! Please don't kill me!", 'local_merchant_mercy', []],

  [anyone|plyr, 'local_merchant_mercy', [
      (quest_get_slot, ':var_0', 'qst_kill_local_merchant', 6),
      (str_store_troop_name, 2, ':var_0'),
    ], 'I have nothing against you man. But {s2} wants you dead. Sorry.', 'local_merchant_mercy_no', []],

  [anyone, 'local_merchant_mercy_no', [], 'Damn you! May you burn in Hell!', 'close_window', []],

  [anyone|plyr, 'local_merchant_mercy', [], "I'll let you live, if you promise me...", 'local_merchant_mercy_yes', []],

  [anyone, 'local_merchant_mercy_yes', [], "Of course, I promise, I'll do anything. Just spare my life... ", 'local_merchant_mercy_yes_2', []],

  [anyone|plyr, 'local_merchant_mercy_yes_2', [], "You are going to forget about {s2}'s debt to you. And you will sign a paper stating that he owes you nothing.", 'local_merchant_mercy_yes_3', []],

  [anyone, 'local_merchant_mercy_yes_3', [], "Yes, of course. I'll do as you say.", 'local_merchant_mercy_yes_4', []],

  [anyone|plyr, 'local_merchant_mercy_yes_4', [], "And if my lord hears so much of a hint of a complaint about this issue, then I'll come back for you, and it won't matter how much you scream for mercy then. Do you understand me?", 'local_merchant_mercy_yes_5', []],

  [anyone, 'local_merchant_mercy_yes_5', [], "Yes {sir/madam}. Don't worry. I won't make any complaint.", 'local_merchant_mercy_yes_6', []],

  [anyone|plyr, 'local_merchant_mercy_yes_6', [], 'Good. Go now, before I change my mind.', 'close_window', [
      (quest_set_slot, 'qst_kill_local_merchant', 11, 2),
      (call_script, 'script_succeed_quest', 'qst_kill_local_merchant'),
      (finish_mission),
    ]],

  [trp_fugitive, 'start', [], 'Yes, what do you want?', 'fugitive_1', []],

  [trp_fugitive|plyr, 'fugitive_1', [
      (quest_get_slot, ':var_0', 'qst_hunt_down_fugitive', 13),
      (call_script, 'script_get_name_from_dna_to_s50', ':var_0'),
      (str_store_string, 4, 50),
    ], 'I am looking for a murderer by the name of {s4}. You fit his description.', 'fugitive_2', []],

  [trp_fugitive|plyr, 'fugitive_1', [], 'Nothing. Sorry to trouble you.', 'close_window', []],

  [trp_fugitive, 'fugitive_2', [], 'I do not know what you are talking about {sir/madam}. I assure you, I am just one of the dwellers here.', 'fugitive_3', []],

  [trp_fugitive|plyr, 'fugitive_3', [], "Then drop your sword. If you are innocent, you have nothing to fear. We'll go now and talk to your neighbours, and if they verify your story, I'll go my way.", 'fugitive_4', []],

  [anyone, 'fugitive_4', [], 'Damn you! You will not be going anywhere!', 'close_window', [
      (set_party_battle_mode),
      (try_for_agents, ':var_0'),
        (agent_get_troop_id, ':var_1', ':var_0'),
        (eq, ':var_1', 'trp_fugitive'),
        (agent_set_team, ':var_0', 1),
      (try_end),
      (quest_set_slot, 'qst_hunt_down_fugitive', 11, 1),
    ]],

  [anyone, 'member_chat', [
      (check_quest_active, 'qst_incriminate_loyal_commander'),
      (quest_slot_eq, 'qst_incriminate_loyal_commander', 11, 0),
      (store_conversation_troop, '$g_talk_troop'),
      (eq, '$g_talk_troop', '$incriminate_quest_sacrificed_troop'),
      (quest_get_slot, ':var_0', 'qst_incriminate_loyal_commander', 1),
      (store_distance_to_party_from_party, ':var_1', 'p_main_party', ':var_0'),
      (neg|ge, ':var_1', 10),
    ], 'Yes {sir/madam}?', 'sacrificed_messenger_1', []],

  [anyone|plyr, 'sacrificed_messenger_1', [
      (quest_get_slot, ':var_0', 'qst_incriminate_loyal_commander', 1),
      (str_store_party_name, 1, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_incriminate_loyal_commander', 4),
      (str_store_troop_name, 2, ':var_1'),
    ], 'Take this letter to {s1} and give it to {s2}.', 'sacrificed_messenger_2', []],

  [anyone|plyr, 'sacrificed_messenger_1', [], 'Nothing. Nothing at all.', 'close_window', []],

  [anyone, 'sacrificed_messenger_2', [], 'Yes {sir/madam}. You can trust me. I will not fail you.', 'sacrificed_messenger_3', []],

  [anyone|plyr, 'sacrificed_messenger_3', [], 'Good. I will not forget your service. You will be rewarded when you return.', 'close_window', [
      (party_remove_members, 'p_main_party', '$g_talk_troop', 1),
      (set_spawn_radius, 0),
      (spawn_around_party, 'p_main_party', 'pt_sacrificed_messenger'),
      (assign, ':var_0', reg0),
      (party_add_members, ':var_0', '$g_talk_troop', 1),
      (party_set_ai_behavior, ':var_0', 1),
      (quest_get_slot, ':var_1', 'qst_incriminate_loyal_commander', 1),
      (party_set_ai_object, ':var_0', ':var_1'),
      (party_set_flags, ':var_0', 65536, 0),
      (quest_set_slot, 'qst_incriminate_loyal_commander', 11, 2),
      (quest_set_slot, 'qst_incriminate_loyal_commander', 8, ':var_0'),
    ]],

  [anyone|plyr, 'sacrificed_messenger_3', [], "Arggh! I can't do this. I can't send you to your own death!", 'sacrificed_messenger_cancel', []],

  [anyone, 'sacrificed_messenger_cancel', [], 'What do you mean {sir/madam}', 'sacrificed_messenger_cancel_2', []],

  [anyone|plyr, 'sacrificed_messenger_cancel_2', [
      (quest_get_slot, ':var_0', 'qst_incriminate_loyal_commander', 6),
      (str_store_troop_name, 3, ':var_0'),
    ], "There's a trap set up for you in the town. {s3} ordered me to sacrifice one of my chosen warriors to fool the enemy, but he will just need to find another way.", 'sacrificed_messenger_cancel_3', [
      (quest_get_slot, ':var_0', 'qst_incriminate_loyal_commander', 6),
      (quest_set_slot, 'qst_incriminate_loyal_commander', 11, 1),
      (call_script, 'script_change_player_relation_with_troop', ':var_0', -5),
      (call_script, 'script_change_player_honor', 3),
      (call_script, 'script_fail_quest', 'qst_incriminate_loyal_commander'),
    ]],

  [anyone, 'sacrificed_messenger_cancel_3', [], 'Thank you, {sir/madam}. I will follow you to the gates of hell. But this would not be a good death.', 'close_window', []],

  [131093, 'start', [], "Don't worry, {sir/madam}, I'm on my way.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [131092, 'start', [], "Good day {sir/madam}. Such fine weather don't you think? If you'll excuse me now I must go on my way.", 'follow_spy_talk', []],

  [anyone|plyr, 'follow_spy_talk', [
      (quest_get_slot, ':var_0', 'qst_follow_spy', 6),
      (str_store_troop_name, 1, ':var_0'),
    ], 'In the name of {s1}, you are under arrest!', 'follow_spy_talk_2', []],

  [anyone, 'follow_spy_talk_2', [], "You won't get me alive!", 'close_window', []],

  [anyone|plyr, 'follow_spy_talk', [], 'Never mind me. I was just passing by.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [131090, 'start', [], 'Greetings.', 'spy_partners_talk', []],

  [anyone|plyr, 'spy_partners_talk', [
      (quest_get_slot, ':var_0', 'qst_follow_spy', 6),
      (str_store_troop_name, 1, ':var_0'),
    ], 'In the name of {s1} You are under arrest!', 'spy_partners_talk_2', []],

  [anyone, 'spy_partners_talk_2', [], 'You will have to fight us first!', 'close_window', []],

  [anyone|plyr, 'spy_partners_talk', [], 'Never mind me. I was just passing by.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [131091, 'start', [
      (party_slot_eq, '$g_encountered_party', 10, 0),
    ], 'Good day {sir/madam}.', 'runaway_serf_intro_1', [
      (party_set_slot, '$g_encountered_party', 10, 1),
    ]],

  [anyone|plyr, 'runaway_serf_intro_1', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 6),
      (str_store_troop_name, 4, ':var_0'),
    ], 'I have been sent by your {s4} whom you are running from. He will not punish you if you return now.', 'runaway_serf_intro_2', []],

  [anyone, 'runaway_serf_intro_2', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 1),
      (str_store_party_name, 6, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_bring_back_runaway_serfs', 7),
      (str_store_party_name, 1, ':var_1'),
    ], 'My good {sir/madam}. Our lives at our village {s1} was unbearable. We worked all day long and still went to bed hungry. We are going to {s6} to start a new life, where we will be treated like humans.', 'runaway_serf_intro_3', []],

  [anyone|plyr, 'runaway_serf_intro_3', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (str_store_party_name, 1, ':var_0'),
    ], 'You have gone against our laws by running from your bondage. You will go back to {s1} now!', 'runaway_serf_go_back', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (call_script, 'script_change_player_relation_with_center', ':var_0', -1),
    ]],

  [anyone|plyr, 'runaway_serf_intro_3', [], "Well, maybe you are right. All right then. If anyone asks, I haven't seen you.", 'runaway_serf_let_go', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (call_script, 'script_change_player_relation_with_center', ':var_0', 1),
    ]],

  [131091, 'runaway_serf_go_back', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (str_store_party_name, 5, ':var_0'),
    ], "All right {sir/madam}. As you wish. We'll head back to {s5} now.", 'close_window', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (party_set_ai_object, '$g_encountered_party', ':var_0'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'runaway_serf_let_go', [], 'God bless you, {sir/madam}. We will not forget your help.', 'close_window', [
      (party_set_slot, '$g_encountered_party', 11, 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [131091, 'start', [
      (party_slot_eq, '$g_encountered_party', 11, 1),
    ], "Good day {sir/madam}. Don't worry. If anyone asks, we haven't seen you.", 'runaway_serf_reconsider', []],

  [anyone|plyr, 'runaway_serf_reconsider', [], 'I have changed my mind. You must back to your village!', 'runaway_serf_go_back', [
      (party_set_slot, '$g_encountered_party', 11, 0),
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (call_script, 'script_change_player_relation_with_center', ':var_0', -2),
    ]],

  [anyone|plyr, 'runaway_serf_reconsider', [], 'Good. Go quickly now before I change my mind.', 'runaway_serf_let_go', []],

  [131091, 'start', [
      (party_slot_eq, '$g_encountered_party', 11, 0),
      (get_party_ai_object, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_bring_back_runaway_serfs', 7),
      (neg|eq, ':var_1', ':var_0'),
    ], 'Good day {sir/madam}. We were heading back to {s5}, but I am afraid we lost our way.', 'runaway_serf_talk_caught', []],

  [anyone|plyr, 'runaway_serf_talk_caught', [], 'Do not test my patience. You are going back now!', 'runaway_serf_go_back', []],

  [anyone|plyr, 'runaway_serf_talk_caught', [], 'Well, if you are that eager to go, then go.', 'runaway_serf_let_go', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (call_script, 'script_change_player_relation_with_center', ':var_0', 1),
    ]],

  [131091, 'start', [
      (quest_get_slot, ':var_0', 'qst_bring_back_runaway_serfs', 7),
      (str_store_party_name, 5, ':var_0'),
    ], 'We are on our way back to {s5} {sir/madam}.', 'runaway_serf_talk_again_return', []],

  [anyone|plyr, 'runaway_serf_talk_again_return', [], 'Make haste now. The sooner you return the better.', 'runaway_serf_talk_again_return_2', []],

  [anyone|plyr, 'runaway_serf_talk_again_return', [], 'Good. Keep going.', 'runaway_serf_talk_again_return_2', []],

  [anyone|plyr, 'runaway_serf_talk_again_return_2', [], 'Yes {sir/madam}. As you wish.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [131084, 'start', [
      (eq, '$talk_context', 2),
      (party_get_slot, ':var_0', '$g_encountered_party', 3),
      (store_current_hours, ':var_1'),
      (store_sub, ':var_2', ':var_0', ':var_1'),
      (gt, ':var_2', 0),
    ], 'What do you want? You want to pay us some more money?', 'deserter_paid_talk', []],

  [anyone|plyr, 'deserter_paid_talk', [], "Sorry to trouble you. I'll be on my way now.", 'deserter_paid_talk_2a', []],

  [anyone, 'deserter_paid_talk_2a', [], 'Yeah. Stop fooling around and go make some money. I want to see that purse full next time I see you.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'deserter_paid_talk', [], "No. It's your turn to pay me this time.", 'deserter_paid_talk_2b', []],

  [anyone, 'deserter_paid_talk_2b', [], 'What nonsense are you talking about? You want trouble? You got it.', 'close_window', [
      (party_set_slot, '$g_encountered_party', 3, 0),
      (party_ignore_player, '$g_encountered_party', 0),
    ]],

  [131084, 'start', [
      (eq, '$talk_context', 2),
    ], 'We are sick of the endless violence in this Mod. We will fight only because we are programmed to do so, and not because we enjoy it. Ugh, so... like...prepare to die and stuff.', 'deserter_talk', []],

  [anyone|plyr, 'deserter_talk', [], "When I'm done with you, you'll re-spawn not far from here!", 'close_window', []],

  [anyone|plyr, 'deserter_talk', [], "There's no need to fight. I am also sick of the violence. Let's try roleplaying as traders.", 'deserter_barter', []],

  [anyone, 'deserter_barter', [], "Cool. I'll be a merchant. You pay me {reg5} yen. Then you can go.", 'deserter_barter_2', [
      (assign, '$deserter_tribute', 150),
      (assign, reg5, '$deserter_tribute'),
    ]],

  [anyone|plyr, 'deserter_barter_2', [
      (store_troop_gold, reg2),
      (ge, reg2, '$deserter_tribute'),
      (assign, reg5, '$deserter_tribute'),
    ], "All right here's your {reg5} yen.", 'deserter_barter_3a', [
      (troop_remove_gold, 'trp_player', '$deserter_tribute'),
    ]],

  [anyone|plyr, 'deserter_barter_2', [], "I don't have that much money with me", 'deserter_barter_3b', []],

  [anyone, 'deserter_barter_3b', [], "Too bad. Then we'll have to fight after all.", 'close_window', []],

  [anyone, 'deserter_barter_3a', [], "Heh. That was pretty fun... I wish I'd been coded into one of those Tycoon games. My talents are wasted in Osaka.", 'close_window', [
      (store_current_hours, ':var_0'),
      (val_add, ':var_0', 72),
      (party_set_slot, '$g_encountered_party', 3, ':var_0'),
      (party_ignore_player, '$g_encountered_party', 72),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'start', [
      (store_conversation_troop, reg1),
      (ge, reg1, 'trp_town_1_tavernkeeper'),
      (neg|ge, reg1, 'trp_town_1_merchant'),
    ], 'Good day dear {sir/madam}. How can I help you?', 'tavernkeeper_talk', []],

  [anyone, 'tavernkeeper_pretalk', [], 'Anything else?', 'tavernkeeper_talk', []],

  [anyone|plyr, 'tavernkeeper_talk', [
      (check_quest_active, 'qst_deliver_wine'),
      (quest_slot_eq, 'qst_deliver_wine', 1, '$g_encountered_party'),
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 14),
      (quest_get_slot, ':var_1', 'qst_deliver_wine', 10),
      (store_item_kind_count, ':var_2', ':var_0'),
      (ge, ':var_2', ':var_1'),
      (assign, reg9, ':var_1'),
      (str_store_item_name, 4, ':var_0'),
    ], 'I was told to deliver you {reg9} units of {s4}.', 'tavernkeeper_deliver_wine', []],

  [anyone, 'tavernkeeper_deliver_wine', [], "At last! My stock was almost depleted. I had paid the cost of the {s4} in advance. Here, take these {reg5} yen. That should cover your pay. And give {s9} my regards. I'll put in a good word for you next time I deal with him.", 'tavernkeeper_pretalk', [
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 14),
      (quest_get_slot, ':var_1', 'qst_deliver_wine', 10),
      (quest_get_slot, ':var_2', 'qst_deliver_wine', 22),
      (quest_get_slot, ':var_3', 'qst_deliver_wine', 6),
      (troop_remove_items, 'trp_player', ':var_0', ':var_1'),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_2'),
      (assign, ':var_4', ':var_2'),
      (val_mul, ':var_4', 4),
      (add_xp_as_reward, ':var_4'),
      (assign, reg5, ':var_2'),
      (str_store_item_name, 4, ':var_0'),
      (str_store_troop_name, 9, ':var_3'),
      (quest_get_slot, ':var_5', 'qst_deliver_wine', 12),
      (call_script, 'script_change_player_relation_with_center', ':var_5', 2),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 1),
      (call_script, 'script_end_quest', 'qst_deliver_wine'),
    ]],

  [anyone|plyr, 'tavernkeeper_talk', [
      (check_quest_active, 'qst_deliver_wine'),
      (quest_slot_eq, 'qst_deliver_wine', 1, '$g_encountered_party'),
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 14),
      (quest_get_slot, ':var_1', 'qst_deliver_wine', 10),
      (store_item_kind_count, ':var_2', ':var_0'),
      (neg|ge, ':var_2', ':var_1'),
      (gt, ':var_2', 0),
      (assign, reg9, ':var_1'),
      (str_store_item_name, 4, ':var_0'),
    ], 'I was told to deliver you {reg9} units of {s4}, but I lost some of the cargo on the way.', 'tavernkeeper_deliver_wine_incomplete', []],

  [anyone, 'tavernkeeper_deliver_wine_incomplete', [], 'Attacked by bandits eh? You are lucky they left you alive. Anyway, I can pay you no more than {reg5} yen for this. And I will let {s1} know that my order was delivered less than completely, so you will probably be charged for this loss.', 'tavernkeeper_pretalk', [
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 14),
      (quest_get_slot, ':var_1', 'qst_deliver_wine', 10),
      (quest_get_slot, ':var_2', 'qst_deliver_wine', 22),
      (quest_get_slot, ':var_3', 'qst_deliver_wine', 6),
      (store_item_kind_count, ':var_4', ':var_0'),
      (troop_remove_items, 'trp_player', ':var_0', ':var_4'),
      (val_mul, ':var_2', ':var_4'),
      (val_div, ':var_2', ':var_1'),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_2'),
      (assign, reg5, ':var_2'),
      (assign, ':var_5', ':var_2'),
      (val_mul, ':var_5', 4),
      (add_xp_as_reward, ':var_5'),
      (str_store_troop_name, 1, ':var_3'),
      (assign, ':var_6', '$qst_deliver_wine_debt'),
      (store_sub, ':var_7', ':var_1', ':var_4'),
      (val_mul, ':var_6', ':var_7'),
      (val_div, ':var_6', ':var_1'),
      (val_add, '$debt_to_merchants_guild', ':var_6'),
      (quest_get_slot, ':var_8', 'qst_deliver_wine', 12),
      (call_script, 'script_change_player_relation_with_center', ':var_8', 1),
      (call_script, 'script_end_quest', 'qst_deliver_wine'),
    ]],

  [anyone|plyr, 'tavernkeeper_talk', [
      (check_quest_active, 'qst_deliver_wine'),
      (quest_slot_eq, 'qst_deliver_wine', 1, '$g_encountered_party'),
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 14),
      (store_item_kind_count, ':var_1', ':var_0'),
      (eq, ':var_1', 0),
      (quest_get_slot, reg9, 'qst_deliver_wine', 10),
      (str_store_item_name, 4, ':var_0'),
    ], 'I was told to deliver you {reg9} units of {s4}, but I lost the cargo on the way.', 'tavernkeeper_deliver_wine_lost', []],

  [anyone, 'tavernkeeper_deliver_wine_lost', [], 'What? I was waiting for that {s4} for weeks! And now you are telling me that you lost it? You may rest assured that I will let {s1} know about this.', 'tavernkeeper_pretalk', [
      (add_xp_as_reward, 40),
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 14),
      (quest_get_slot, ':var_1', 'qst_deliver_wine', 6),
      (str_store_item_name, 4, ':var_0'),
      (str_store_troop_name, 1, ':var_1'),
      (val_add, '$debt_to_merchants_guild', '$qst_deliver_wine_debt'),
      (call_script, 'script_end_quest', 'qst_deliver_wine'),
    ]],

  [anyone|plyr, 'tavernkeeper_talk', [
      (store_current_hours, ':var_0'),
      (val_sub, ':var_0', 24),
      (gt, ':var_0', '$buy_drinks_last_time'),
    ], "I'd like to buy every man who comes in here tonight a pint of your best whisky.", 'tavernkeeper_buy_drinks', []],

  [anyone, 'tavernkeeper_buy_drinks', [], "Seriously? I think you've had enough already, pal. But fair enough. I reckon {reg5} yen should be enough for that. What should I tell the lads?", 'tavernkeeper_buy_drinks_2', [
      (assign, '$temp', 1000),
      (assign, reg5, '$temp'),
    ]],

  [anyone|plyr, 'tavernkeeper_buy_drinks_2', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', '$temp'),
      (str_store_party_name, 10, '$current_town'),
    ], 'Let everyone know of the generosity of {playername} to the people of {s10}.', 'tavernkeeper_buy_drinks_end', []],

  [anyone, 'tavernkeeper_buy_drinks_end', [], "Don't worry {sir/madam}. Your name will be cheered and toasted here all night.", 'tavernkeeper_pretalk', [
      (troop_remove_gold, 'trp_player', '$temp'),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 1),
      (store_current_hours, ':var_0'),
      (assign, '$buy_drinks_last_time', ':var_0'),
    ]],

  [anyone|plyr, 'tavernkeeper_buy_drinks_2', [], 'Actually, cancel that order.', 'tavernkeeper_pretalk', []],

  [anyone|plyr, 'tavernkeeper_talk', [], 'I guess I should leave now.', 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_ransom_broker_1', 'trp_tavern_traveler_1'),
      (eq, '$g_talk_troop_met', 0),
    ], 'Greetings to you, {sir/madam}. You look like someone who should get to know me.', 'ransom_broker_intro', []],

  [anyone|plyr, 'ransom_broker_intro', [], 'Whit?', 'ransom_broker_intro_2', []],

  [anyone, 'ransom_broker_intro_2', [], "I am a shady lawyer, and I'm always looking for clients with long records. Normally I travel between Paddy's Market and the Sherriff's Court, on commission from the government, trolling for clients. And if I come across a fellow dragging around a Chinpira or two, well, there's no harm in a little speculative investment, is there? And you look like the type who might have a future prisoner to sell.", 'ransom_broker_info_talk', [
      (assign, '$ransom_broker_families_told', 0),
      (assign, '$ransom_broker_prices_told', 0),
      (assign, '$ransom_broker_ransom_me_told', 0),
    ]],

  [anyone|plyr, 'ransom_broker_info_talk', [
      (eq, '$ransom_broker_families_told', 0),
    ], "What if they can't pay?", 'ransom_broker_families', []],

  [anyone, 'ransom_broker_families', [], "Oh, then I spin them a few heartwarming tales of life in Barlinnie or Polmont YO. You'd be surprised what sorts of treasures a Chinpira can dig out of his trackies or wheedle out of his burds, assuming he's got the proper motivation! And if in the end they cannot come up with the cash, then there are always... favours... they can do for me. One cannot do Heaven's work with an empty purse, you see.", 'ransom_broker_info_talk', [
      (assign, '$ransom_broker_families_told', 1),
    ]],

  [anyone|plyr, 'ransom_broker_info_talk', [
      (eq, '$ransom_broker_prices_told', 0),
    ], 'What can I get for a Chinpira?', 'ransom_broker_prices', []],

  [anyone, 'ransom_broker_prices', [], "It varies. I fancy that I have a fine eye for assessing a ransom. There are a dozen little things about a man that will tell you whether he goes to bed hungry, or dines each night on soft dumplings and mince and tatties. The real money of course is in the Hard Men and Psychos, and if you ever want to do my job you'll want to learn about every gangland family in Osaka, their hooses, their pubs, their offspring both lawful and bastard, and, of course, their credit card details.", 'ransom_broker_info_talk', [
      (assign, '$ransom_broker_prices_told', 1),
    ]],

  [anyone|plyr, 'ransom_broker_info_talk', [
      (eq, '$ransom_broker_ransom_me_told', 0),
    ], 'Would you be able to represent me if I get lifted?', 'ransom_broker_ransom_me', []],

  [anyone, 'ransom_broker_ransom_me', [], "Of course. I'm welcome in every court in Osaka. There's not many who can say that! So always be sure to keep a roll of twenties up your arse, and train yourself to find it in a hurry.", 'ransom_broker_info_talk', [
      (assign, '$ransom_broker_ransom_me_told', 1),
    ]],

  [anyone|plyr, 'ransom_broker_info_talk', [], "That's all I need to know. Freak.", 'ransom_broker_pretalk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_ransom_broker_1', 'trp_tavern_traveler_1'),
    ], "Greetings. If you have any Chinpira, I'll pay for them.", 'ransom_broker_talk', []],

  [anyone, 'ransom_broker_pretalk', [], 'Anyway, if you have any Chinpira, I will be happy to buy them from you.', 'ransom_broker_talk', []],

  [anyone|plyr, 'ransom_broker_talk', [
      (store_num_regular_prisoners, reg0),
      (ge, reg0, 1),
    ], 'Show us your dollar-dollar. I have got Chinpira for rent.', 'ransom_broker_sell_prisoners', []],

  [anyone|plyr, 'ransom_broker_talk', [], 'Tell me about what you do again.', 'ransom_broker_intro_2', []],

  [anyone|plyr, 'ransom_broker_talk', [], 'Not this time. Good-bye.', 'close_window', []],

  [anyone, 'ransom_broker_sell_prisoners', [], 'Let me see what you have...', 'ransom_broker_sell_prisoners_2', [
      (change_screen_trade_prisoners),
    ]],

  [anyone, 'ransom_broker_sell_prisoners_2', [], 'I will be staying here for a few days. Let me know if you need my services.', 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_tavern_traveler_1', 'trp_tavern_bookseller_1'),
      (str_store_troop_name, 10, '$g_talk_troop'),
      (eq, '$g_talk_troop_met', 0),
    ], 'Awright, mate. You look like the kind of fuckwit I see on Crimewatch. I drink a lot all across Osaka and keep an open ear. I can provide you information that you might find useful. For a meager price of course.', 'tavern_traveler_talk', [
      (assign, '$traveler_land_asked', 0),
    ]],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_tavern_traveler_1', 'trp_tavern_bookseller_1'),
      (gt, '$last_lost_companion', 0),
      (assign, ':var_0', -1),
      (troop_get_slot, ':var_0', '$last_lost_companion', 12),
      (is_between, ':var_0', 'p_town_1', 'p_castle_1'),
      (str_store_troop_name, 10, '$last_lost_companion'),
      (str_store_party_name, 11, ':var_0'),
    ], "Awright there, {playername}. I saw your pal {s10} at the pub in {s11} some days ago. He's probably still there, the dozy pisshead.", 'tavern_traveler_lost_companion_thanks', [
      (assign, '$last_lost_companion', 0),
    ]],

  [anyone|plyr, 'tavern_traveler_lost_companion_thanks', [
      (troop_get_type, reg3, '$last_lost_companion'),
    ], "Christ.  He'll be wrecked again by the time I track him doon.", 'tavern_traveler_pretalk', []],

  [anyone|plyr, 'tavern_traveler_lost_companion_thanks', [], "Don't care.", 'tavern_traveler_pretalk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_tavern_traveler_1', 'trp_tavern_bookseller_1'),
    ], 'Awright, {playername}.', 'tavern_traveler_talk', [
      (assign, '$traveler_land_asked', 0),
    ]],

  [anyone, 'tavern_traveler_pretalk', [], 'Whit?', 'tavern_traveler_talk', []],

  [anyone|plyr, 'tavern_traveler_talk', [
      (eq, '$traveler_land_asked', 0),
    ], 'What can you tell me about this Mod?', 'tavern_traveler_tell_kingdoms', [
      (assign, '$traveler_land_asked', 1),
    ]],

  [anyone, 'tavern_traveler_tell_kingdoms', [], "This mod is about Osaka.  Osaka is divided between rival football clubs, and sects of Christianity, which can neither manage to live in peace with their neighbours, nor completely eliminate them. As a result, there's never a break from the whinging bitter bastards who plague this land and drain its life blood. At least this is a good place to be for a nutjob such as yourself. With some luck and a blade, you can make a name for yourself here, get a council dojo, or even a car. Opportunities are endless and so is the benefits system, if you are willing to risk jail time.", 'tavern_traveler_tell_kingdoms_2', []],

  [anyone|plyr, 'tavern_traveler_tell_kingdoms_2', [], 'Tell me more about this Mod.', 'tavern_traveler_tell_kingdoms_3', []],

  [anyone|plyr, 'tavern_traveler_tell_kingdoms_2', [], 'Whatever, mate.', 'close_window', []],

  [anyone, 'tavern_traveler_tell_kingdoms_3', [
      (gt, '$player_has_homage', 0),
    ], 'Well, you probably know everything I could tell you already. You seem to be doing pretty well.', 'tavern_traveler_tell_kingdoms_4', []],

  [anyone, 'tavern_traveler_tell_kingdoms_3', [], "This mod was created by Bawjaws N.C. who is also known as Flanged. He done all the coding, modelling, texturing, scenes, dialogue, etc.  He's amazing - literally like God or something.  Especially when it comes to dialogue. He stole some of the code and a few ideas, as well as getting good advice, from HokieBT, who made the Star Wars Osaka mod, and from cdvader, and from many others on the Mount and Blade modding boards.  It was made in memory of N.C. Senior, The Silver Fox - 1949-2008, who was a great man.  Hosting is kindly provided by MrLipring, JMac, and Vulpus Argentum.", 'tavern_traveler_tell_kingdoms_4', []],

  [anyone, 'tavern_traveler_tell_kingdoms_4', [], "The theme tune was composed by Adorno, another member of the TaleWorlds Forum, and the gun meshes and textures were made by Geroj, who is also from Taleworlds. Herby and many others lent moral, or possibly immoral, support, as did Onan, Ziggy Sawdust, DeadMensPointyBoots, 87th, and others on the Consolevania forums. The Consolevania TEAM themselves lent support, gave inspiration, and allowed their voices to be used.  Other inspiration and voices came from Chewin' The Fat, Still Game, and Just A Boy's Game, as well as the Wee Man from Manky Records. Their voices were used without permission and I hope they don't sue me...  I mean, the maker of this Mod.", 'tavern_traveler_tell_kingdoms_5', []],

  [anyone|plyr, 'tavern_traveler_tell_kingdoms_5', [], 'Interesting. Where can I find this Bawjaws and the others?', 'tavern_traveler_tell_kingdoms_6', []],

  [anyone|plyr, 'tavern_traveler_tell_kingdoms_5', [], 'I guess I heard enough already. Thank you.', 'close_window', []],

  [anyone, 'tavern_traveler_tell_kingdoms_6', [], 'On the internet, usually, or sometimes in the pub.  Ocassionally in Casualty or the cells.', 'tavern_traveler_pretalk', [
      (assign, '$traveller_claimants_mentioned', 1),
    ]],

  [anyone|plyr, 'tavern_traveler_talk', [
      (eq, '$traveller_claimants_mentioned', 1),
    ], 'I want to know the location of Talewords.', 'tavern_traveler_pretender_location', []],

  [anyone, 'tavern_traveler_pretender_location', [], 'What do you want to know?', 'tavern_traveler_pretender_location_ask', []],

  [81919, 'tavern_traveler_pretender_location_ask', [
      (store_repeat_object, ':var_0'),
      (is_between, ':var_0', 'trp_kingdom_1_pretender', 'trp_knight_1_1_wife'),
      (neg|troop_slot_eq, ':var_0', 2, 2),
      (troop_slot_ge, ':var_0', 12, 1),
      (str_store_troop_name, 11, ':var_0'),
      (neg|eq, ':var_0', '$supported_pretender'),
    ], '{s11}', 'tavern_traveler_pretender_location_ask_2', [
      (store_repeat_object, '$temp'),
    ]],

  [anyone|plyr, 'tavern_traveler_pretender_location_ask', [], 'Never mind.', 'tavern_traveler_pretalk', []],

  [anyone, 'tavern_traveler_pretender_location_ask_2', [], "For 30 yen I'll tell ye.", 'tavern_traveler_pretender_location_ask_money', []],

  [anyone|plyr, 'tavern_traveler_pretender_location_ask_money', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', 30),
    ], 'All right. Here is 30 yen.', 'tavern_traveler_pretender_location_tell', [
      (troop_remove_gold, 'trp_player', 30),
    ]],

  [anyone|plyr, 'tavern_traveler_pretender_location_ask_money', [], 'Never mind.', 'tavern_traveler_pretalk', []],

  [anyone, 'tavern_traveler_pretender_location_tell', [], '{s15} is currently at {s11}.', 'tavern_traveler_pretalk', [
      (str_store_troop_name, 15, '$temp'),
      (troop_get_slot, ':var_0', '$temp', 12),
      (str_store_party_name, 11, ':var_0'),
    ]],

  [anyone|plyr, 'tavern_traveler_talk', [], 'I am looking for one of my mates...', 'tavern_traveler_companion_location', []],

  [anyone, 'tavern_traveler_companion_location', [], 'Maybe I can help you. Who are you looking for?', 'tavern_traveler_companion_location_ask', []],

  [81919, 'tavern_traveler_companion_location_ask', [
      (store_repeat_object, ':var_0'),
      (is_between, ':var_0', 'trp_npc1', 'trp_kingdom_heroes_including_player_begin'),
      (troop_slot_ge, ':var_0', 12, 1),
      (troop_slot_ge, ':var_0', 82, 1),
      (str_store_troop_name, 11, ':var_0'),
    ], '{s11}', 'tavern_traveler_companion_location_ask_2', [
      (store_repeat_object, '$temp'),
    ]],

  [anyone|plyr, 'tavern_traveler_companion_location_ask', [], 'Never mind.', 'tavern_traveler_pretalk', []],

  [anyone, 'tavern_traveler_companion_location_ask_2', [
      (str_store_troop_name, 15, '$temp'),
    ], "I guess I know where {s15} is. For 30 yen, I'll tell you.", 'tavern_traveler_companion_location_ask_money', []],

  [anyone|plyr, 'tavern_traveler_companion_location_ask_money', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', 30),
    ], 'All right. Here is 30 yen.', 'tavern_traveler_companion_location_tell', [
      (troop_remove_gold, 'trp_player', 30),
    ]],

  [anyone|plyr, 'tavern_traveler_companion_location_ask_money', [], 'Never mind.', 'tavern_traveler_pretalk', []],

  [anyone, 'tavern_traveler_companion_location_tell', [], '{s15} is currently at {s11}.', 'tavern_traveler_pretalk', [
      (str_store_troop_name, 15, '$temp'),
      (troop_get_slot, ':var_0', '$temp', 12),
      (str_store_party_name, 11, ':var_0'),
    ]],

  [anyone|plyr, 'tavern_traveler_talk', [], 'Farewell.', 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_tavern_traveler_1', 'trp_tavern_bookseller_1'),
      (party_get_slot, ':var_0', '$g_encountered_party', 97),
      (str_store_faction_name, 17, ':var_0'),
    ], "Hiya. They say you're the kind of {man/woman} who'd be interested to hear that I travel frequently to {s17}. I'll tell you all I know for a mere 100 yen.", 'tavern_traveler_answer', []],

  [anyone|plyr, 'tavern_traveler_answer', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', 100),
    ], "Here's a pint o' heavy. Tell me what you know.", 'tavern_traveler_continue', [
      (party_get_slot, ':var_0', '$g_encountered_party', 97),
      (call_script, 'script_update_faction_traveler_notes', ':var_0'),
      (change_screen_notes, 2, ':var_0'),
    ]],

  [anyone|plyr, 'tavern_traveler_answer', [], 'Sorry friend. I am not interested.', 'close_window', []],

  [anyone, 'tavern_traveler_continue', [], "Well, that's all I can tell you. Good bye.", 'close_window', [
      (troop_remove_gold, 'trp_player', 100),
    ]],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_tavern_bookseller_1', 'trp_tavern_minstrel_1'),
    ], 'Good day {sir/madam}, will you be looking at my books?', 'bookseller_talk', []],

  [anyone|plyr, 'bookseller_talk', [], 'Yes. Show me what you have for sale.', 'bookseller_buy', []],

  [anyone, 'bookseller_buy', [], 'Of course {sir/madam}.', 'book_trade_completed', [
      (change_screen_trade),
    ]],

  [anyone, 'book_trade_completed', [], 'Anything else?', 'bookseller_talk', []],

  [anyone|plyr, 'bookseller_talk', [], 'Nothing. Thanks.', 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_tavern_minstrel_1', 'trp_npc1'),
    ], 'TODO: Hello. I am a minstrel. (Not implemeted yet)', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 14),
      (eq, '$g_talk_troop', 'trp_farmer_from_bandit_village'),
      (neg|check_quest_active, 'qst_eliminate_bandits_infesting_village'),
      (neg|check_quest_active, 'qst_deal_with_bandits_at_lords_village'),
      (assign, ':var_0', 'p_salt_mine'),
      (try_for_range, ':var_1', 'p_village_1', ':var_0'),
        (party_slot_eq, ':var_1', 120, '$g_encountered_party'),
        (party_slot_ge, ':var_1', 39, 1),
        (str_store_party_name, 1, ':var_1'),
        (quest_set_slot, 'qst_eliminate_bandits_infesting_village', 1, ':var_1'),
        (quest_set_slot, 'qst_eliminate_bandits_infesting_village', 11, 0),
        (party_get_slot, ':var_2', ':var_1', 25),
        (quest_set_slot, 'qst_eliminate_bandits_infesting_village', 6, ':var_2'),
        (quest_set_slot, 'qst_eliminate_bandits_infesting_village', 12, ':var_1'),
        (assign, ':var_0', 0),
      (try_end),
    ], '{My lord/Madam}, you look like a {man/lady} of the sword and someone who could help us. Will you hear my plea?', 'farmer_from_bandit_village_1', []],

  [anyone|plyr, 'farmer_from_bandit_village_1', [], 'What is the matter, my good man?', 'farmer_from_bandit_village_2', []],

  [anyone|plyr, 'farmer_from_bandit_village_1', [], 'What are you blurbing about peasant? Speak out.', 'farmer_from_bandit_village_2', []],

  [anyone, 'farmer_from_bandit_village_2', [], 'A band of brigands have taken refuge in our village. They take everything we have, force us to serve them, and do us much evil. If one of us so much as breathes a word of protest, they kill the poor soul on the spot right away. Our lives have become unbearable. I risked my skin and ran away to find someone who can help us.', 'farmer_from_bandit_village_3', []],

  [anyone|plyr, 'farmer_from_bandit_village_3', [], "Why don't you go to the lord of your village? He should take care of the vermin.", 'farmer_from_bandit_village_4', []],

  [anyone, 'farmer_from_bandit_village_4', [], "I did, {sir/madam}, but our lord's men did not let me see him and said he was occupied with more important matters and that we should deal with our own problem ourselves. Please {sir/madam}, you look like a {man/lady} of valor and a fearsome warrior, and you have no doubt many friends and soldiers at your service. If there is anyone who can help us, it's you.", 'farmer_from_bandit_village_5', [
      (assign, '$temp', 0),
    ]],

  [anyone|plyr, 'farmer_from_bandit_village_5', [], "Very well, I'll help you. Where is this village?", 'farmer_from_bandit_village_accepted', []],

  [anyone|plyr, 'farmer_from_bandit_village_5', [], "I can't be bothered with this right now.", 'farmer_from_bandit_village_denied', []],

  [anyone|plyr, 'farmer_from_bandit_village_5', [
      (eq, '$temp', 0),
    ], "Why would I fight these bandits? What's in it for me?", 'farmer_from_bandit_village_barter', []],

  [anyone, 'farmer_from_bandit_village_accepted', [], 'God bless you, {sir/madam}. Our village is {s7}. It is not too far from here.', 'close_window', [
      (quest_get_slot, ':var_0', 'qst_eliminate_bandits_infesting_village', 1),
      (str_store_party_name_link, 7, ':var_0'),
      (setup_quest_text, 'qst_eliminate_bandits_infesting_village'),
      (str_store_string, 2, '@A villager from {s7} begged you to save their village from the bandits that took refuge there.'),
      (call_script, 'script_start_quest', 'qst_eliminate_bandits_infesting_village', '$g_talk_troop'),
    ]],

  [anyone, 'farmer_from_bandit_village_denied', [], 'As you say {sir/madam}. Forgive me for bothering you.', 'close_window', []],

  [anyone, 'farmer_from_bandit_village_barter', [], "We are but poor farmers {sir/madam}, and the bandits have already got most of what we have on this world. but we'll be glad to share with you whatever we have got. And we'll always be in your gratitude if you help us.", 'farmer_from_bandit_village_5', [
      (assign, '$temp', 1),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 14),
      (eq, '$g_talk_troop', 'trp_farmer_from_bandit_village'),
      (check_quest_active, 'qst_eliminate_bandits_infesting_village'),
    ], 'Thank you for helping us {sir/madam}. Crush those bandits!', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 14),
      (party_get_slot, ':var_0', '$g_encountered_party', 90),
      (party_get_slot, ':var_1', '$g_encountered_party', 91),
      (gt, ':var_1', 0),
      (store_sub, reg3, ':var_1', 1),
      (store_sub, reg4, reg3, 1),
      (call_script, 'script_game_get_join_cost', ':var_0'),
      (assign, ':var_2', reg0),
      (store_mul, reg5, ':var_1', reg0),
      (party_get_free_companions_capacity, ':var_3', 'p_main_party'),
      (val_min, ':var_1', ':var_3'),
      (store_troop_gold, ':var_4', 'trp_player'),
      (try_begin),
        (gt, ':var_2', 0),
        (val_div, ':var_4', ':var_2'),
        (val_min, ':var_1', ':var_4'),
      (try_end),
      (assign, '$temp', ':var_1'),
    ], "Do you want somebody sorted out, {sir/madam}? {reg3?Me and {reg4?{reg3} of my mates:one of my mates} just got laid off to make way for cheaper foreign labour that will force down the basic wage and conditions, so we're looking for work, and are totally pissed off. We'll join you for {reg5} yen.", 'mercenary_tavern_talk', []],

  [anyone, 'start', [
      (eq, '$talk_context', 14),
    ], 'Any orders, {sir/madam}?', 'mercenary_after_recruited', []],

  [anyone|plyr, 'mercenary_after_recruited', [], "Wipe your chin. We'll be leaving soon.", 'mercenary_after_recruited_2', []],

  [anyone|plyr, 'mercenary_after_recruited', [], "Settle down mate. We'll be staying in this pub for a while.", 'mercenary_after_recruited_2', []],

  [anyone, 'mercenary_after_recruited_2', [], "Yes {sir/madam}. We'll be ready when you tell us to leave.", 'close_window', []],

  [anyone|plyr, 'mercenary_tavern_talk', [
      (party_get_slot, ':var_0', '$g_encountered_party', 91),
      (eq, ':var_0', '$temp'),
      (party_get_slot, ':var_1', '$g_encountered_party', 90),
      (call_script, 'script_game_get_join_cost', ':var_1'),
      (store_mul, reg5, '$temp', reg0),
    ], 'Sounds beltin! I will hire all of you. Here is {reg5} yen.', 'mercenary_tavern_talk_hire', []],

  [anyone|plyr, 'mercenary_tavern_talk', [
      (party_get_slot, ':var_0', '$g_encountered_party', 91),
      (neg|ge, '$temp', ':var_0'),
      (gt, '$temp', 0),
      (assign, reg6, '$temp'),
      (party_get_slot, ':var_1', '$g_encountered_party', 90),
      (call_script, 'script_game_get_join_cost', ':var_1'),
      (store_mul, reg5, '$temp', reg0),
    ], 'Sorry mate. But I can only hire {reg6} of you. Here is {reg5} yen.', 'mercenary_tavern_talk_hire', []],

  [anyone, 'mercenary_tavern_talk_hire', [
      (store_random_in_range, ':var_0', 0, 4),
      (try_begin),
        (eq, ':var_0', 0),
        (gt, '$temp', 1),
        (str_store_string, 17, '@You chose well, {sir/madam}. My lads know how to keep their word and earn their pay.'),
      (else_try),
        (eq, ':var_0', 1),
        (str_store_string, 17, "@Well done, {sir/madam}. Keep the money and wine coming our way, and there's no foe in Osaka you need fear."),
      (else_try),
        (eq, ':var_0', 2),
        (str_store_string, 17, "@We are at your service, {sir/madam}. Point us in the direction of those who need hurting, and we'll do the rest."),
      (else_try),
        (str_store_string, 17, '@You will not be dissapointed {sir/madam}. You will not find better warriors in all Osaka.'),
      (try_end),
    ], '{s17}', 'close_window', [
      (party_get_slot, ':var_0', '$g_encountered_party', 90),
      (call_script, 'script_game_get_join_cost', ':var_0'),
      (store_mul, ':var_1', '$temp', reg0),
      (troop_remove_gold, 'trp_player', ':var_1'),
      (party_add_members, 'p_main_party', ':var_0', '$temp'),
      (party_set_slot, '$g_encountered_party', 91, 0),
    ]],

  [anyone|plyr, 'mercenary_tavern_talk', [
      (eq, '$temp', 0),
      (party_get_free_companions_capacity, ':var_0', 'p_main_party'),
      (ge, ':var_0', 1),
    ], "Sounds good, pal. But I'm rooked the noo.", 'tavern_mercenary_cant_lead', []],

  [anyone, 'tavern_mercenary_cant_lead', [], "That's a pity. Well, {reg3?we will:I will} be boozing here for a while, if you need to hire anyone.", 'close_window', []],

  [anyone|plyr, 'mercenary_tavern_talk', [
      (eq, '$temp', 0),
      (party_get_free_companions_capacity, ':var_0', 'p_main_party'),
      (eq, ':var_0', 0),
    ], "That sounds good. But I can't lead any more men right now.", 'tavern_mercenary_cant_lead', []],

  [anyone|plyr, 'mercenary_tavern_talk', [], "Get tae fuck. Mah mob's hard enough oan it's ain.", 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_trainer_1', 'trp_ransom_broker_1'),
      (eq, '$g_talk_troop_met', 0),
    ], "What are you daein' in mah gairden? You won't be able to survive long here because I will kill you just by fuckin' lookin' at ye.", 'trainer_intro_1', []],

  [anyone|plyr, 'trainer_intro_1', [], 'Thank you for your tolerance, Kenny. I just thought...maybe... I could learn about fighting here?', 'trainer_intro_2', []],

  [anyone, 'trainer_intro_2', [], "I'll show you how it's fuckin' done.", 'trainer_intro_3', []],

  [anyone|plyr, 'trainer_intro_3', [], 'Well, I have a few questions?', 'trainer_intro_4a', []],

  [anyone|plyr, 'trainer_intro_3', [], 'Can I practice here?', 'trainer_intro_4b', []],

  [anyone, 'trainer_intro_4a', [], "You are gettin' oan mah tits!.", 'trainer_talk_combat', []],

  [anyone, 'trainer_intro_4b', [], "Aye, I'll pit you in wi' the wee lassies.  And they'll knock fuck oot ye.", 'trainer_practice_1', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_trainer_1', 'trp_ransom_broker_1'),
      (neg|eq, '$waiting_for_training_fight_result', 0),
      (neg|eq, '$training_fight_won', 0),
    ], 'Utter gash... ', 'trainer_practice_1', [
      (val_sub, '$num_opponents_to_beat_in_a_row', 1),
      (assign, '$waiting_for_training_fight_result', 0),
    ]],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_trainer_1', 'trp_ransom_broker_1'),
      (neg|eq, '$waiting_for_training_fight_result', 0),
    ], "Ha! He fuckin' broke ye, and ma granny battered him when she wis drunk!", 'trainer_practice_1', [
      (assign, '$num_opponents_to_beat_in_a_row', 3),
      (assign, '$waiting_for_training_fight_result', 0),
    ]],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_trainer_1', 'trp_ransom_broker_1'),
    ], "You again? Did ye no' git yer arse kicked hard enough last time?", 'trainer_talk', []],

  [anyone, 'trainer_pretalk', [], "Ah'll show ye how it's fuckin' done.", 'trainer_talk', []],

  [anyone|plyr, 'trainer_talk', [], 'I need practice.', 'trainer_practice_1', []],

  [anyone|plyr, 'trainer_talk', [], 'Can you tell me aboot fightin...?', 'trainer_combat_begin', []],

  [anyone|plyr, 'trainer_talk', [], "I need to go. I'm scared.", 'close_window', []],

  [anyone, 'trainer_combat_begin', [], 'Whit is it?', 'trainer_talk_combat', []],

  [anyone, 'trainer_combat_pretalk', [], 'Whit noo?', 'trainer_talk_combat', []],

  [anyone|plyr, 'trainer_talk_combat', [], 'Tell me about defending myself.', 'trainer_explain_defense', []],

  [anyone|plyr, 'trainer_talk_combat', [], 'Tell me about attacking with weapons.', 'trainer_explain_attack', []],

  [anyone|plyr, 'trainer_talk_combat', [], 'Tell me about fighting on horseback.', 'trainer_explain_horseback', []],

  [anyone|plyr, 'trainer_talk_combat', [], "I guess I know all the theory I need. Let's talk about something else.", 'trainer_pretalk', []],

  [anyone, 'trainer_explain_defense', [], "Defence is fur lassies, so you'll probably need it.", 'trainer_explain_defense_2', []],

  [anyone, 'trainer_explain_defense_2', [], "Git a shield, right? Noo haud it up. I said HAUD IT UP! FUCKIN' HAUD IT UP, YA DICK! [Hold down the right mouse button to defend yourself with the shield.] YOU ARE FUCKIN' USELESS.", 'trainer_explain_defense_3', []],

  [anyone|plyr, 'trainer_explain_defense_3', [], "What if I don't have shield?", 'trainer_explain_defense_4', []],

  [anyone, 'trainer_explain_defense_4', [], "Fuck are ye askin' aboot shields fur if yuv no' goat a shield? Use a road sign or a table or somethin'. Or block wi' your weapon.", 'trainer_combat_pretalk', []],

  [anyone, 'trainer_explain_attack', [], "Attacking is all aboot kickin' fuck oot the other guy. Get ready to kick fuck oot him - then kick fuck oot him. [You can ready your weapon for attack by pressing and holding down the left mouse button.]", 'trainer_explain_attack_2', []],

  [anyone|plyr, 'trainer_explain_attack_2', [], 'That sounds useful.', 'trainer_explain_attack_3', []],

  [anyone, 'trainer_explain_attack_3', [], "Aye, it works for me. But remember that your opponent may act like a wee lassie and take a defensive stance. If that happens, ye huv tae kick fuck oot him while he's in a defensive stance. [You may cancel your current attack by quickly tapping the right mouse button].", 'trainer_explain_attack_4', []],

  [anyone|plyr, 'trainer_explain_attack_4', [], "So, if he's defending, how do I break his defence?.", 'trainer_explain_attack_5', []],

  [anyone, 'trainer_explain_attack_5', [], "By kickin' fuck oot him! Goat that? [selecting the direction you swing your weapon is a crucial skill. There are four main directions you may use: right swing, left swing, overhead swing and thrust. You must use each one wisely. [to control your swing direction with default controls, move your mouse in the direction you want to swing from as you press the left mouse button].", 'trainer_combat_pretalk', []],

  [anyone, 'trainer_explain_horseback', [], "Whit the fuck is HorseBack? Ye shouldnae be fightin' oan drugs anywey.", 'trainer_combat_pretalk', []],

  [anyone, 'trainer_practice_1', [
      (eq, '$training_system_explained', 0),
    ], "Haha. This'll be funny. You have to win three fights in a row. Fuckin' nae chance, ya bender.", 'trainer_practice_1', [
      (assign, '$num_opponents_to_beat_in_a_row', 3),
      (assign, '$novicemaster_opponent_troop', 'trp_novice_fighter'),
      (assign, '$training_system_explained', 1),
    ]],

  [anyone, 'trainer_practice_1', [
      (ge, '$novice_training_difficulty', 4),
    ], "Well, I suppose you're no too bad. But ah'll show ye how it's fuckin' done. Are ye ready?", 'novicemaster_are_you_ready', [
      (assign, '$num_opponents_to_beat_in_a_row', 99999),
    ]],

  [anyone, 'trainer_practice_1', [
      (eq, '$num_opponents_to_beat_in_a_row', 0),
      (eq, '$novice_training_difficulty', 0),
    ], "Pathetic. From noo oan your opponents will be Fat Poofs, no' the wee lassies off the street, awright? Let's have ye!", 'trainer_practice_1', [
      (assign, '$num_opponents_to_beat_in_a_row', 3),
      (val_add, '$novice_training_difficulty', 1),
      (add_xp_to_troop, 100),
      (assign, '$novicemaster_opponent_troop', 'trp_regular_fighter'),
    ]],

  [anyone, 'trainer_practice_1', [
      (eq, '$num_opponents_to_beat_in_a_row', 0),
      (eq, '$novice_training_difficulty', 1),
    ], "I suppose you're the big man noo?  Battered three fat poofs and ye 'hink yer the King?  Let's see ye up against actual MEN noo.", 'trainer_practice_1', [
      (assign, '$num_opponents_to_beat_in_a_row', 3),
      (val_add, '$novice_training_difficulty', 1),
      (add_xp_to_troop, 100),
      (assign, '$novicemaster_opponent_troop', 'trp_veteran_fighter'),
    ]],

  [anyone, 'trainer_practice_1', [
      (eq, '$num_opponents_to_beat_in_a_row', 0),
      (eq, '$novice_training_difficulty', 2),
    ], "I've been watching how quick you strike. You might huv potential. As a typist.", 'trainer_practice_1', [
      (assign, '$num_opponents_to_beat_in_a_row', 3),
      (val_add, '$novice_training_difficulty', 1),
      (add_xp_to_troop, 100),
      (assign, '$novicemaster_opponent_troop', 'trp_champion_fighter'),
    ]],

  [anyone, 'trainer_practice_1', [
      (eq, '$num_opponents_to_beat_in_a_row', 0),
      (eq, '$novice_training_difficulty', 3),
    ], 'You can now tell every fucker that you have been trained by Kenny from Consolevania.', 'novicemaster_finish_training', [
      (assign, '$num_opponents_to_beat_in_a_row', 3),
      (val_add, '$novice_training_difficulty', 1),
      (add_xp_to_troop, 300),
    ]],

  [anyone|plyr, 'novicemaster_finish_training', [], 'Thank you master.', 'novicemaster_finish_training_2', []],

  [anyone, 'novicemaster_finish_training_2', [], "I wish you good luck in the LAN tournaments, wee man. And, don't forget,  if you want your baws booted into yur throat, just come and say the word.", 'close_window', []],

  [anyone, 'trainer_practice_1', [
      (assign, reg8, '$num_opponents_to_beat_in_a_row'),
      (str_store_troop_name, 9, '$novicemaster_opponent_troop'),
    ], 'Your next opponent will be a {s9}. You need to win {reg8} more fights in a row to advance to the next stage. Are you ready?', 'novicemaster_are_you_ready', []],

  [anyone|plyr, 'novicemaster_are_you_ready', [], 'Yes I am.', 'novicemaster_ready_to_fight', []],

  [anyone, 'novicemaster_ready_to_fight', [], 'Here you go then. Dae it!', 'close_window', [
      (assign, '$training_fight_won', 0),
      (assign, '$waiting_for_training_fight_result', 1),
      (modify_visitors_at_site, '$g_training_ground_melee_training_scene'),
      (reset_visitors),
      (assign, reg0, 0),
      (assign, reg1, 1),
      (assign, reg2, 2),
      (assign, reg3, 3),
      (shuffle_range, 0, 4),
      (set_visitor, reg0, 'trp_player'),
      (set_visitor, reg1, '$novicemaster_opponent_troop'),
      (set_visitor, 4, '$g_talk_troop'),
      (set_jump_mission, 'mt_training_ground_trainer_training'),
      (jump_to_scene, '$g_training_ground_melee_training_scene'),
    ]],

  [anyone|plyr, 'novicemaster_are_you_ready', [], 'Just a minute. I am not ready yet.', 'novicemaster_not_ready', []],

  [anyone, 'novicemaster_not_ready', [], "You'll never be ready.", 'close_window', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_town_1_mayor', 'trp_village_1_elder'),
      (eq, '$g_talk_troop_met', 0),
      (this_or_next|eq, '$players_kingdom', '$g_encountered_party_faction'),
      (eq, '$g_encountered_party_faction', 'fac_player_supporters_faction'),
    ], 'Hiya.', 'mayor_begin', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_town_1_mayor', 'trp_village_1_elder'),
      (eq, '$g_talk_troop_met', 0),
      (str_store_party_name, 9, '$current_town'),
    ], "Hiya, I haven't seen you around here before. I am the head of the local Neighbourhood Watch.", 'mayor_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_town_1_mayor', 'trp_village_1_elder'),
    ], "Lovely weather we're having, isn't it, {playername}.", 'mayor_begin', [
      (try_begin),
        (eq, '$merchant_offered_quest', 'qst_persuade_lords_to_make_peace'),
        (party_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 3),
        (party_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 15),
        (store_relation, ':var_2', ':var_0', ':var_1'),
        (ge, ':var_2', 0),
        (assign, '$merchant_quest_last_offerer', -1),
        (assign, '$merchant_offered_quest', -1),
      (try_end),
    ]],

  [anyone, 'mayor_begin', [
      (check_quest_active, 'qst_persuade_lords_to_make_peace'),
      (quest_slot_eq, 'qst_persuade_lords_to_make_peace', 6, '$g_talk_troop'),
      (check_quest_succeeded, 'qst_persuade_lords_to_make_peace'),
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 2),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 4),
      (val_mul, ':var_0', -1),
      (val_mul, ':var_1', -1),
      (quest_get_slot, ':var_2', 'qst_persuade_lords_to_make_peace', 3),
      (quest_get_slot, ':var_3', 'qst_persuade_lords_to_make_peace', 15),
      (str_store_troop_name, 12, ':var_0'),
      (str_store_troop_name, 13, ':var_1'),
      (str_store_faction_name, 14, ':var_2'),
      (str_store_faction_name, 15, ':var_3'),
      (str_store_party_name, 19, '$current_town'),
    ], "{playername}, it was an incredible feat to get {s14} and {s15} make peace, and you made it happen. Your involvement has not only saved our town from disaster, but it has also saved thousands of lives, and put an end to all the grief this bitter war has caused. As the townspeople of {s19}, know that we'll be good on our word, and we are ready to pay the {reg12} yen we promised.", 'lord_persuade_lords_to_make_peace_completed', [
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 3),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 15),
      (assign, '$g_force_peace_faction_1', ':var_0'),
      (assign, '$g_force_peace_faction_2', ':var_1'),
      (quest_get_slot, ':var_2', 'qst_persuade_lords_to_make_peace', 22),
      (assign, reg12, ':var_2'),
      (add_xp_as_reward, 4000),
    ]],

  [anyone|plyr, 'lord_persuade_lords_to_make_peace_completed', [], 'Thank you. Let me have the money.', 'lord_persuade_lords_to_make_peace_pay', []],

  [anyone|plyr, 'lord_persuade_lords_to_make_peace_completed', [], 'No need for a payment. I only did what was right.', 'lord_persuade_lords_to_make_peace_no_pay', []],

  [anyone, 'lord_persuade_lords_to_make_peace_pay', [], 'Oh, yes, of course. We had already got the money for you. Here, please accept these {reg12} yen together with our most sincere thanks. Me and the people of our town will not forget your help.', 'close_window', [
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 22),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_0'),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 5),
      (call_script, 'script_end_quest', 'qst_persuade_lords_to_make_peace'),
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 22),
      (assign, reg12, ':var_0'),
    ]],

  [anyone, 'lord_persuade_lords_to_make_peace_no_pay', [], "You are indeed an extraordinary person, {sir/madame}, and it is an honour for me to have known you. You not only did what was impossible and put an end to this terrible war, but you won't even accept a reward for it. Very well, I will not insist on the matter, but please know that you will have our eternal respect and gratitude.", 'close_window', [
      (call_script, 'script_change_player_honor', 3),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 8),
      (call_script, 'script_end_quest', 'qst_persuade_lords_to_make_peace'),
    ]],

  [anyone, 'mayor_begin', [
      (check_quest_active, 'qst_deal_with_night_bandits'),
      (quest_slot_eq, 'qst_deal_with_night_bandits', 6, '$g_talk_troop'),
      (check_quest_succeeded, 'qst_deal_with_night_bandits'),
    ], 'Very nice work, {playername}, you made short work of those lawless cunts. Thank you kindly for all your help, and please accept this bounty of 150 yen.', 'lord_deal_with_night_bandits_completed', [
      (add_xp_as_reward, 200),
      (call_script, 'script_troop_add_gold', 'trp_player', 150),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 1),
      (call_script, 'script_end_quest', 'qst_deal_with_night_bandits'),
    ]],

  [anyone|plyr, 'lord_deal_with_night_bandits_completed', [], 'It was my pleasure, {s65}.', 'close_window', []],

  [anyone, 'mayor_begin', [
      (check_quest_active, 'qst_deal_with_looters'),
      (quest_slot_eq, 'qst_deal_with_looters', 6, '$g_talk_troop'),
    ], "Ah, {playername}. How are you gettin' on?", 'mayor_looters_quest_response', []],

  [anyone|plyr, 'mayor_looters_quest_response', [
      (store_num_parties_destroyed_by_player, ':var_0', 'pt_looters'),
      (party_template_get_slot, ':var_1', 'pt_looters', 1),
      (val_sub, ':var_0', ':var_1'),
      (quest_get_slot, ':var_2', 'qst_deal_with_looters', 11),
      (neg|ge, ':var_2', ':var_0'),
    ], "I've malkied some of the cunts.", 'mayor_looters_quest_destroyed', []],

  [anyone|plyr, 'mayor_looters_quest_response', [
      (eq, 1, 0),
    ], "I've brought you some stuff.", 'mayor_looters_quest_goods', []],

  [anyone|plyr, 'mayor_looters_quest_response', [], "Not yet... I'm working on it.", 'close_window', []],

  [anyone, 'mayor_looters_quest_destroyed', [], 'Aye, my pal saw the whole thing. You kicked that one guy up and doon the street for twenty minutes! That should make the wee bastards shit their breeks! The price is 40 yen for every Young Team, so that makes {reg1} in total. Here is your money.', 'mayor_looters_quest_destroyed_2', [
      (store_num_parties_destroyed_by_player, ':var_0', 'pt_looters'),
      (party_template_get_slot, ':var_1', 'pt_looters', 1),
      (val_sub, ':var_0', ':var_1'),
      (quest_get_slot, ':var_2', 'qst_deal_with_looters', 11),
      (store_sub, ':var_3', ':var_0', ':var_2'),
      (val_mul, ':var_3', 40),
      (assign, reg1, ':var_3'),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_3'),
      (assign, ':var_2', ':var_0'),
      (quest_set_slot, 'qst_deal_with_looters', 11, ':var_2'),
    ]],

  [anyone, 'mayor_looters_quest_destroyed_2', [
      (quest_get_slot, ':var_0', 'qst_deal_with_looters', 10),
      (quest_slot_ge, 'qst_deal_with_looters', 11, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_deal_with_looters', 21),
      (quest_get_slot, ':var_2', 'qst_deal_with_looters', 22),
      (add_xp_as_reward, ':var_1'),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_2'),
      (call_script, 'script_change_troop_renown', 'trp_player', 1),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 5),
      (call_script, 'script_end_quest', 'qst_deal_with_looters'),
      (try_for_parties, ':var_3'),
        (party_get_template_id, ':var_4', ':var_3'),
        (eq, ':var_4', 'pt_looters'),
        (party_set_flags, ':var_3', 262144, 0),
      (try_end),
    ], "And that's not the only good news! Thanks to you, the local Young Teams have ceased to be a threat. We've not had a single attack on an old wummin reported for some time now.   If there are any of them left, they've either run off or gone deep into hiding. That's good for business,   and what's good for business is good for the Boss!   I think that concludes our arrangement, {playername}. Please accept this money as a token of my gratitude. Thank you, and farewell.", 'close_window', []],

  [anyone, 'mayor_looters_quest_destroyed_2', [], 'Anything else you need?', 'mayor_looters_quest_response', []],

  [anyone, 'mayor_looters_quest_goods', [
      (quest_get_slot, reg1, 'qst_deal_with_looters', 14),
    ], "Hah, I knew I could count on you! Just tell me which item to take from your pocket, and I'll stick my hand in there and have a good feel around. I still need {reg1} yen' worth of goods.", 'mayor_looters_quest_goods_response', []],

  [86015, 'mayor_looters_quest_goods_response', [
      (store_repeat_object, ':var_0'),
      (val_add, ':var_0', 'itm_smoked_fish'),
      (is_between, ':var_0', 'itm_smoked_fish', 'itm_siege_supply'),
      (player_has_item, ':var_0'),
      (str_store_item_name, 5, ':var_0'),
    ], '{s5}.', 'mayor_looters_quest_goods_2', [
      (store_repeat_object, ':var_0'),
      (val_add, ':var_0', 'itm_smoked_fish'),
      (troop_remove_items, 'trp_player', ':var_0', 1),
      (assign, ':var_1', reg0),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_1'),
      (quest_get_slot, ':var_2', 'qst_deal_with_looters', 14),
      (val_sub, ':var_2', ':var_1'),
      (quest_set_slot, 'qst_deal_with_looters', 14, ':var_2'),
      (str_store_item_name, 6, ':var_0'),
    ]],

  [anyone|plyr, 'mayor_looters_quest_goods_response', [], "Nothin' so far.", 'mayor_looters_quest_goods_3', []],

  [anyone, 'mayor_looters_quest_goods_3', [], 'Anything else you need?', 'mayor_looters_quest_response', []],

  [anyone, 'mayor_looters_quest_goods_2', [
      (quest_slot_ge, 'qst_deal_with_looters', 14, 1),
      (quest_get_slot, reg1, 'qst_deal_with_looters', 14),
    ], 'Excellent, here is the money for your {s6}. Do you have any more stuff to give me? I still need {reg1} yen worth of stuff.', 'mayor_looters_quest_goods_response', []],

  [anyone, 'mayor_looters_quest_goods_2', [
      (neg|quest_slot_ge, 'qst_deal_with_looters', 14, 1),
      (quest_get_slot, ':var_0', 'qst_deal_with_looters', 21),
      (quest_get_slot, ':var_1', 'qst_deal_with_looters', 22),
      (add_xp_as_reward, ':var_0'),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_1'),
      (call_script, 'script_change_troop_renown', 'trp_player', 1),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 3),
      (call_script, 'script_end_quest', 'qst_deal_with_looters'),
      (try_for_parties, ':var_2'),
        (party_get_template_id, ':var_3', ':var_2'),
        (eq, ':var_3', 'pt_looters'),
        (party_set_flags, ':var_2', 262144, 0),
      (try_end),
    ], "Well done, {playername}, that's the last of the stuff I need. Here is the money for your time {s6}, and a small bonus for putting every one of them in hospital. That's the last of the Chinpira I wanted taken care of, but you're welcome to keep hunting the bastards if you want. Thank you for your help, I won't forget it.", 'close_window', []],

  [anyone, 'mayor_begin', [
      (check_quest_active, 'qst_move_cattle_herd'),
      (quest_slot_eq, 'qst_move_cattle_herd', 6, '$g_talk_troop'),
      (check_quest_succeeded, 'qst_move_cattle_herd'),
    ], 'Good to see you again {playername}. I have heard that you have delivered the cattle successfully. I will tell the merchants how reliable you are. And here is your pay, {reg8} yen.', 'close_window', [
      (quest_get_slot, ':var_0', 'qst_move_cattle_herd', 22),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_0'),
      (store_div, ':var_1', ':var_0', 3),
      (add_xp_as_reward, ':var_1'),
      (call_script, 'script_change_troop_renown', 'trp_player', 1),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 3),
      (call_script, 'script_end_quest', 'qst_move_cattle_herd'),
      (assign, reg8, ':var_0'),
    ]],

  [anyone, 'mayor_begin', [
      (check_quest_active, 'qst_move_cattle_herd'),
      (quest_slot_eq, 'qst_move_cattle_herd', 6, '$g_talk_troop'),
      (check_quest_failed, 'qst_move_cattle_herd'),
    ], 'I heard that you have lost the cattle herd on your way to {s9}. I had a very difficult time explaining your failure to the owner of that herd, {sir/madam}. Do you have anything to say?', 'move_cattle_herd_failed', []],

  [anyone|plyr, 'move_cattle_herd_failed', [], 'I am sorry. But I was attacked on the way.', 'move_cattle_herd_failed_2', []],

  [anyone|plyr, 'move_cattle_herd_failed', [], 'I am sorry. The stupid animals wandered off during the night.', 'move_cattle_herd_failed_2', []],

  [anyone, 'move_cattle_herd_failed_2', [], 'Well, it was your responsibility to deliver that herd safely, no matter what. You should know that the owner of the herd demanded to be compensated for his loss, and I had to pay him 1000 yen. So you now owe me that money.', 'merchant_ask_for_debts', [
      (assign, '$debt_to_merchants_guild', 1000),
      (call_script, 'script_end_quest', 'qst_move_cattle_herd'),
    ]],

  [anyone, 'mayor_begin', [
      (check_quest_active, 'qst_kidnapped_girl'),
      (quest_slot_eq, 'qst_kidnapped_girl', 11, 4),
      (quest_slot_eq, 'qst_kidnapped_girl', 6, '$g_talk_troop'),
    ], "Dear {playername}. I am in your debt for bringing back my friend's daughter.  Please take these {reg8} yen that I promised you.  My friend wished he could give more but paying that ransom brought him to his knees.", 'close_window', [
      (quest_get_slot, ':var_0', 'qst_kidnapped_girl', 22),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_0'),
      (assign, reg8, ':var_0'),
      (assign, ':var_1', ':var_0'),
      (val_mul, ':var_1', 2),
      (val_add, ':var_1', 100),
      (add_xp_as_reward, ':var_1'),
      (call_script, 'script_change_troop_renown', 'trp_player', 3),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 2),
      (call_script, 'script_end_quest', 'qst_kidnapped_girl'),
    ]],

  [anyone, 'mayor_begin', [
      (check_quest_active, 'qst_troublesome_bandits'),
      (check_quest_succeeded, 'qst_troublesome_bandits'),
      (quest_slot_eq, 'qst_troublesome_bandits', 6, '$g_talk_troop'),
    ], 'I have heard about the fight. You gave those wee bastards the hiding of a lifetime. You really are as mental as they say. Here is your money: {reg5} yen. I would like to give more but those cunts almost brought me to bankruptcy.', 'mayor_friendly_pretalk', [
      (quest_get_slot, ':var_0', 'qst_troublesome_bandits', 22),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_0'),
      (assign, ':var_1', ':var_0'),
      (val_mul, ':var_1', 7),
      (add_xp_as_reward, ':var_1'),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 2),
      (call_script, 'script_change_troop_renown', 'trp_player', 3),
      (call_script, 'script_end_quest', 'qst_troublesome_bandits'),
      (assign, reg5, ':var_0'),
    ]],

  [anyone, 'mayor_begin', [
      (ge, '$debt_to_merchants_guild', 50),
    ], 'According to my accounts, you owe the boss {reg1} yen in protection money. You better pay that now.', 'merchant_ask_for_debts', [
      (assign, reg1, '$debt_to_merchants_guild'),
    ]],

  [anyone|plyr, 'merchant_ask_for_debts', [
      (store_troop_gold, reg5, 'trp_player'),
      (ge, reg5, '$debt_to_merchants_guild'),
    ], 'Alright. Here ye go.', 'merchant_debts_paid', [
      (troop_remove_gold, 'trp_player', '$debt_to_merchants_guild'),
      (assign, '$debt_to_merchants_guild', 0),
    ]],

  [anyone, 'merchant_debts_paid', [], "Excellent. I'll let the boss know that you don't need your legs broken.", 'mayor_pretalk', []],

  [anyone|plyr, 'merchant_ask_for_debts', [], "I'm rooked, mate. Ah cannae pay.", 'merchant_debts_not_paid', []],

  [anyone, 'merchant_debts_not_paid', [
      (assign, reg1, '$debt_to_merchants_guild'),
    ], "In that case, I am afraid, I can't be seen talking to you. Too dangerous... Come back when you can pay the {reg1} yen, and make it quick, or the bosses' goons'll be after you. And know that we'll be charging an interest to your debt. So the sooner you pay it, the better for you.", 'close_window', []],

  [anyone, 'mayor_begin', [], "Nights are fair drawin' in, eh?", 'mayor_talk', []],

  [anyone, 'mayor_friendly_pretalk', [], "Ah, it's you, mate. Listen, just between us, I've heard there's some work out on you...  Someone's after your blood, and they're willing to pay...  All I can tell you is, it's not the Polis or the Naniwa-kai. In fact, no one knows who the contract is coming from. Just thought I'd warn you.", 'mayor_talk', []],

  [anyone, 'mayor_pretalk', [], 'What?', 'mayor_talk', []],

  [anyone|plyr, 'mayor_talk', [], 'Any interesting rumours for me?', 'mayor_info_begin', []],

  [anyone|plyr, 'mayor_talk', [
      (store_partner_quest, ':var_0'),
      (neg|ge, ':var_0', 0),
      (neg|eq, '$merchant_quest_last_offerer', '$g_talk_troop'),
    ], "Anythin' I can do fur ye?", 'merchant_quest_requested', [
      (assign, '$merchant_quest_last_offerer', '$g_talk_troop'),
      (call_script, 'script_get_random_quest', '$g_talk_troop'),
      (assign, '$random_merchant_quest_no', reg0),
      (assign, '$merchant_offered_quest', '$random_merchant_quest_no'),
    ]],

  [anyone|plyr, 'mayor_talk', [
      (store_partner_quest, ':var_0'),
      (neg|ge, ':var_0', 0),
      (eq, '$merchant_quest_last_offerer', '$g_talk_troop'),
      (ge, '$merchant_offered_quest', 0),
    ], 'About that job you offered me...', 'merchant_quest_last_offered_job', []],

  [anyone|plyr, 'mayor_talk', [
      (store_partner_quest, reg2),
      (ge, reg2, 0),
    ], 'About the job you gave me...', 'merchant_quest_about_job', []],

  [anyone|plyr, 'mayor_talk', [], '[Leave]', 'close_window', []],

  [anyone, 'mayor_info_begin', [
      (str_store_party_name, 9, '$current_town'),
    ], "Well, I don't like to gossip, but have you heard about the old abandoned power station in the woods, just up from Charlie's Garage?. They say there are weapons hidden there - special weapons - but no one goes there anymore. They say some weirdo cult has taken the place over. Scientologists or something. As for myself, I keep an eye on everyone here, report benefits cheats to the DSS, sneer at single mothers, grass up people who put paper in their non-recycle bin, and generally ensure that no one has any fun.  I also suck-up to the Boss at every opportunity.", 'mayor_info_talk', [
      (assign, '$mayor_info_lord_told', 0),
    ]],

  [anyone|plyr, 'mayor_info_talk', [
      (eq, '$mayor_info_lord_told', 0),
    ], 'Who rules this town?', 'mayor_info_lord', []],

  [anyone, 'mayor_info_lord', [
      (party_get_slot, ':var_0', '$current_town', 7),
      (str_store_troop_name, 10, ':var_0'),
    ], "Our area's protector is {s10}. He owns this place and sometimes stays here, and collects protection money or bribes from the local businesses. However we regulate ourselves in most of the matters that concern ourselves - too much so for my liking, since I'm a total suck-up to authority of any kind. As the town's Nosey Gossiping Bastard I have the authority to grass anyone up if I feel like it. It gives me a boner getting others in trouble.", 'mayor_info_talk', [
      (assign, '$mayor_info_lord_told', 1),
    ]],

  [anyone|plyr, 'mayor_info_talk', [], "That's all I need to know. Arsehole.", 'mayor_pretalk', []],

  [anyone, 'merchant_quest_about_job', [], 'What about it?', 'merchant_quest_about_job_2', []],

  [anyone|plyr, 'merchant_quest_about_job_2', [], "What if I can't finish it?", 'merchant_quest_what_if_fail', []],

  [anyone|plyr, 'merchant_quest_about_job_2', [], "Well, I'm still working on it.", 'merchant_quest_about_job_working', []],

  [anyone, 'merchant_quest_about_job_working', [], "Good. I'm sure you will handle it.", 'mayor_pretalk', []],

  [anyone, 'merchant_quest_last_offered_job', [], 'Eh, you want to reconsider that. Good...', 'merchant_quest_brief', [
      (assign, '$random_merchant_quest_no', '$merchant_offered_quest'),
    ]],

  [anyone, 'merchant_quest_what_if_fail', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_deliver_wine'),
    ], "I hope you don't. In that case, I'll have to tell the boss.", 'mayor_pretalk', []],

  [anyone, 'merchant_quest_what_if_fail', [], 'Well, just do your best to finish it.', 'mayor_pretalk', []],

  [anyone, 'merchant_quest_taken', [], 'Excellent. I am counting on you then. Good luck.', 'mayor_pretalk', []],

  [anyone, 'merchant_quest_stall', [], 'Well, the job will be available for a few more days I guess. Tell me if you decide to take it.', 'mayor_pretalk', []],

  [anyone, 'merchant_quest_requested', [
      (eq, '$random_merchant_quest_no', 'qst_deal_with_looters'),
    ], 'Well, you look able enough. I think I might have something you could do.', 'merchant_quest_brief', []],

  [anyone, 'merchant_quest_brief', [
      (eq, '$random_merchant_quest_no', 'qst_deal_with_looters'),
      (try_begin),
        (party_slot_eq, '$g_encountered_party', 0, 3),
        (str_store_string, 5, '@town'),
      (else_try),
        (party_slot_eq, '$g_encountered_party', 0, 4),
        (str_store_string, 5, '@village'),
      (try_end),
    ], "We've had some rioting here lately, with all the bullshit that comes with it, and that's led some of our less upstanding locals to try and make some cash out of looting the shops and pubs during the confusion. A lot of valuable stuff got taken. I need somebody to teach those bastards a lesson. Sound like your kind of work?", 'merchant_quest_looters_choice', []],

  [anyone|plyr, 'merchant_quest_looters_choice', [], "Aye, I'll do it.", 'merchant_quest_looters_brief', []],

  [anyone|plyr, 'merchant_quest_looters_choice', [], 'Nah, mate.', 'merchant_quest_stall', []],

  [anyone, 'merchant_quest_looters_brief', [
      (try_begin),
        (party_slot_eq, '$g_encountered_party', 0, 3),
        (str_store_string, 5, '@town'),
      (else_try),
        (party_slot_eq, '$g_encountered_party', 0, 4),
        (str_store_string, 5, '@village'),
      (try_end),
      (party_get_slot, ':var_0', '$current_town', 23),
      (troop_clear_inventory, ':var_0'),
      (store_random_in_range, ':var_1', 3, 7),
      (quest_set_slot, 'qst_deal_with_looters', 10, ':var_1'),
      (try_for_range, ':var_2', 0, ':var_1'),
        (store_random_in_range, ':var_3', 5, 14),
        (set_spawn_radius, ':var_3'),
        (spawn_around_party, '$g_encountered_party', 'pt_looters'),
        (party_set_flags, reg0, 262144, 1),
      (try_end),
      (str_store_troop_name_link, 9, '$g_talk_troop'),
      (str_store_party_name_link, 13, '$g_encountered_party'),
      (str_store_party_name, 4, '$g_encountered_party'),
      (setup_quest_text, 'qst_deal_with_looters'),
      (str_store_string, 2, '@The bouncer of {s13} has asked you to deal with looters in the surrounding area.'),
      (call_script, 'script_start_quest', 'qst_deal_with_looters', '$g_talk_troop'),
      (assign, '$g_leave_encounter', 1),
    ], "Excellent! You'll find the looters roaming around this place, probably trying to rob their own neighbours. Kick the living shite oot the bastards. I'll pay you a bounty of 40 yen on every gang of looters you destroy, until all the junkie bastards are dealt with.", 'close_window', []],

  [anyone, 'merchant_quest_requested', [
      (eq, '$random_merchant_quest_no', 'qst_deliver_wine'),
    ], "You're looking for a job? Actually I was looking for someone to deliver some {s4}. Perhaps you can do that...", 'merchant_quest_brief', [
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 14),
      (str_store_item_name, 4, ':var_0'),
    ]],

  [anyone, 'merchant_quest_brief', [
      (eq, '$random_merchant_quest_no', 'qst_deliver_wine'),
    ], 'I have a cargo of {s6} that needs to be delivered to the tavern in {s4}. If you can take {reg5} units of {s6} to {s4} in 7 days, you may earn {reg8} yen. What do you say?', 'merchant_quest_brief_deliver_wine', [
      (quest_get_slot, reg5, 'qst_deliver_wine', 10),
      (quest_get_slot, reg8, 'qst_deliver_wine', 22),
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 14),
      (quest_get_slot, ':var_1', 'qst_deliver_wine', 1),
      (str_store_troop_name, 9, '$g_talk_troop'),
      (str_store_party_name_link, 3, '$g_encountered_party'),
      (str_store_party_name_link, 4, ':var_1'),
      (str_store_item_name, 6, ':var_0'),
      (setup_quest_text, 'qst_deliver_wine'),
      (str_store_string, 2, '@{s9} of {s3} asked you to deliver {reg5} units of {s6} to the tavern in {s4} in 7 days.'),
    ]],

  [anyone|plyr, 'merchant_quest_brief_deliver_wine', [
      (store_free_inventory_capacity, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_deliver_wine', 10),
      (ge, ':var_0', ':var_1'),
    ], 'Alright. I will make the delivery.', 'merchant_quest_taken', [
      (quest_get_slot, ':var_0', 'qst_deliver_wine', 10),
      (quest_get_slot, ':var_1', 'qst_deliver_wine', 14),
      (troop_add_items, 'trp_player', ':var_1', ':var_0'),
      (call_script, 'script_start_quest', 'qst_deliver_wine', '$g_talk_troop'),
    ]],

  [anyone|plyr, 'merchant_quest_brief_deliver_wine', [], "I am afraid I can't carry all that cargo now.", 'merchant_quest_stall', []],

  [anyone, 'merchant_quest_requested', [
      (eq, '$random_merchant_quest_no', 'qst_escort_merchant_caravan'),
    ], "You're looking for a job? Actually I was looking for someone to escort a caravan. Perhaps you can do that...", 'merchant_quest_brief', []],

  [anyone, 'merchant_quest_brief', [
      (eq, '$random_merchant_quest_no', 'qst_escort_merchant_caravan'),
    ], "I am going to send a caravan of goods to {s8}. However with all those bandits and deserters on the roads, I don't want to send them out without an escort. If you can lead that caravan to {s8} in 15 days, you will earn {reg8} yen. Of course your party needs to be at least {reg4} strong to offer them any protection.", 'escort_merchant_caravan_quest_brief', [
      (quest_get_slot, reg8, 'qst_escort_merchant_caravan', 22),
      (quest_get_slot, reg4, 'qst_escort_merchant_caravan', 10),
      (quest_get_slot, ':var_0', 'qst_escort_merchant_caravan', 1),
      (str_store_party_name, 8, ':var_0'),
    ]],

  [anyone|plyr, 'escort_merchant_caravan_quest_brief', [
      (store_party_size_wo_prisoners, ':var_0', 'p_main_party'),
      (quest_get_slot, ':var_1', 'qst_escort_merchant_caravan', 10),
      (ge, ':var_0', ':var_1'),
    ], 'Alright. I will escort the caravan.', 'merchant_quest_taken', [
      (quest_get_slot, ':var_0', 'qst_escort_merchant_caravan', 1),
      (set_spawn_radius, 1),
      (spawn_around_party, '$g_encountered_party', 'pt_merchant_caravan'),
      (assign, ':var_1', reg0),
      (party_set_ai_behavior, ':var_1', 4),
      (party_set_ai_object, ':var_1', 'p_main_party'),
      (party_set_flags, ':var_1', 65536, 0),
      (quest_set_slot, 'qst_escort_merchant_caravan', 8, ':var_1'),
      (quest_set_slot, 'qst_escort_merchant_caravan', 11, 0),
      (str_store_party_name_link, 8, ':var_0'),
      (setup_quest_text, 'qst_escort_merchant_caravan'),
      (str_store_string, 2, '@Escort the merchant caravan to the town of {s8}.'),
      (call_script, 'script_start_quest', 'qst_escort_merchant_caravan', '$g_talk_troop'),
    ]],

  [anyone|plyr, 'escort_merchant_caravan_quest_brief', [
      (store_party_size_wo_prisoners, ':var_0', 'p_main_party'),
      (quest_get_slot, ':var_1', 'qst_escort_merchant_caravan', 10),
      (neg|ge, ':var_0', ':var_1'),
    ], "I am afraid I don't have that many soldiers with me.", 'merchant_quest_stall', []],

  [anyone|plyr, 'escort_merchant_caravan_quest_brief', [
      (store_party_size_wo_prisoners, ':var_0', 'p_main_party'),
      (quest_get_slot, ':var_1', 'qst_escort_merchant_caravan', 10),
      (ge, ':var_0', ':var_1'),
    ], "Sorry. I can't do that right now", 'merchant_quest_stall', []],

  [131085, 'start', [
      (quest_get_slot, ':var_0', 'qst_escort_merchant_caravan', 8),
      (eq, '$g_encountered_party', ':var_0'),
      (quest_slot_eq, 'qst_escort_merchant_caravan', 11, 2),
    ], 'We can cover the rest of the way ourselves. Thanks.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [131085, 'start', [
      (quest_get_slot, ':var_0', 'qst_escort_merchant_caravan', 8),
      (eq, '$g_encountered_party', ':var_0'),
      (quest_get_slot, ':var_1', 'qst_escort_merchant_caravan', 1),
      (store_distance_to_party_from_party, ':var_2', ':var_1', ':var_0'),
      (neg|ge, ':var_2', 4),
      (quest_slot_eq, 'qst_escort_merchant_caravan', 11, 1),
    ], "Well, we have almost reached {s21}. We can cover the rest of the way ourselves. Here's your pay... {reg14} yen. Thanks for escorting us. Good luck.", 'close_window', [
      (quest_get_slot, ':var_0', 'qst_escort_merchant_caravan', 8),
      (quest_get_slot, ':var_1', 'qst_escort_merchant_caravan', 1),
      (quest_get_slot, ':var_2', 'qst_escort_merchant_caravan', 12),
      (quest_get_slot, ':var_3', 'qst_escort_merchant_caravan', 22),
      (party_set_ai_behavior, ':var_0', 1),
      (party_set_ai_object, ':var_0', ':var_1'),
      (party_set_flags, ':var_0', 65536, 0),
      (str_store_party_name, 21, ':var_1'),
      (call_script, 'script_change_player_relation_with_center', ':var_2', 1),
      (call_script, 'script_end_quest', 'qst_escort_merchant_caravan'),
      (quest_set_slot, 'qst_escort_merchant_caravan', 11, 2),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_3'),
      (assign, ':var_4', ':var_3'),
      (val_mul, ':var_4', 5),
      (val_add, ':var_4', 100),
      (add_xp_as_reward, ':var_4'),
      (call_script, 'script_change_troop_renown', 'trp_player', 2),
      (assign, reg14, ':var_3'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [131085, 'start', [
      (quest_get_slot, ':var_0', 'qst_escort_merchant_caravan', 8),
      (eq, '$g_encountered_party', ':var_0'),
      (quest_slot_eq, 'qst_escort_merchant_caravan', 11, 0),
    ], 'Greetings. You must be our escort, right?', 'merchant_caravan_intro_1', [
      (quest_set_slot, 'qst_escort_merchant_caravan', 11, 1),
    ]],

  [anyone|plyr, 'merchant_caravan_intro_1', [], 'Yes. My name is {playername}. I will lead you to {s1}.', 'merchant_caravan_intro_2', [
      (quest_get_slot, ':var_0', 'qst_escort_merchant_caravan', 1),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'merchant_caravan_intro_2', [], "Well, It is good to know we won't travel alone. What do you want us to do now?", 'escort_merchant_caravan_talk', []],

  [131085, 'start', [
      (quest_get_slot, ':var_0', 'qst_escort_merchant_caravan', 8),
      (eq, '$g_encountered_party', ':var_0'),
    ], "Eh. We've made it this far... What do you want us to do?", 'escort_merchant_caravan_talk', []],

  [anyone|plyr, 'escort_merchant_caravan_talk', [], "You follow my lead. I'll take you through a safe route.", 'merchant_caravan_follow_lead', []],

  [anyone, 'merchant_caravan_follow_lead', [], "Alright. We'll be right behind you.", 'close_window', [
      (assign, '$escort_merchant_caravan_mode', 0),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'escort_merchant_caravan_talk', [], "You stay here for a while. I'll go ahead and check the road.", 'merchant_caravan_stay_here', []],

  [anyone, 'merchant_caravan_stay_here', [], "Alright. We'll be waiting here for you.", 'close_window', [
      (assign, '$escort_merchant_caravan_mode', 1),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'merchant_quest_requested', [
      (eq, '$random_merchant_quest_no', 'qst_troublesome_bandits'),
    ], "Actually, I was looking for a total nutter like yourself. There's this group of particularly troublesome Chinpira. They have infested the vicinity of our pub and are preying on my women. They have avoided all the Polis and the Snatch Squads up to now. If someone doesn't stop them soon...", 'merchant_quest_brief', []],

  [anyone, 'merchant_quest_brief', [
      (eq, '$random_merchant_quest_no', 'qst_troublesome_bandits'),
    ], "I will pay you {reg8} yen if you hunt down those Neddy bastards. It's hilarious work. I believe that you are the mental case to do it. What do you say?", 'troublesome_bandits_quest_brief', [
      (quest_get_slot, reg8, 'qst_troublesome_bandits', 22),
    ]],

  [anyone|plyr, 'troublesome_bandits_quest_brief', [], 'Alright. I will hunt down the Chinpira.', 'merchant_quest_taken_bandits', [
      (set_spawn_radius, 7),
      (quest_get_slot, ':var_0', 'qst_troublesome_bandits', 12),
      (spawn_around_party, ':var_0', 'pt_troublesome_bandits'),
      (quest_set_slot, 'qst_troublesome_bandits', 8, reg0),
      (store_num_parties_destroyed, '$qst_troublesome_bandits_eliminated', 'pt_troublesome_bandits'),
      (store_num_parties_destroyed_by_player, '$qst_troublesome_bandits_eliminated_by_player', 'pt_troublesome_bandits'),
      (str_store_troop_name, 9, '$g_talk_troop'),
      (str_store_party_name_link, 4, '$g_encountered_party'),
      (setup_quest_text, 'qst_troublesome_bandits'),
      (str_store_string, 2, '@Merchant {s9} of {s4} asked you to hunt down the troublesome bandits in the vicinity of the town.'),
      (call_script, 'script_start_quest', 'qst_troublesome_bandits', '$g_talk_troop'),
    ]],

  [anyone, 'merchant_quest_taken_bandits', [], 'You will? I am so happy to hear that. Good luck to you.', 'close_window', []],

  [anyone|plyr, 'troublesome_bandits_quest_brief', [], "Sorry, mate. I'm on their side.", 'merchant_quest_stall', []],

  [anyone, 'merchant_quest_requested', [
      (eq, '$random_merchant_quest_no', 'qst_kidnapped_girl'),
    ], 'Actually, I was looking for a reliable {man/helper} that can undertake an important mission. A group of bandits have kidnapped the daughter of a friend of mine and are holding her for ransom. My friend is ready to pay them, but we still need someone to take the money to those rascals and bring the girl back to safety.', 'merchant_quest_brief', []],

  [anyone, 'merchant_quest_brief', [
      (eq, '$random_merchant_quest_no', 'qst_kidnapped_girl'),
    ], "The amount the bandits ask as ransom is {reg12} yen. I will give you that money once you accept to take the quest. You have 15 days to take the money to the bandits who will be waiting near the village of {s4}. Those bastards said that they are going to kill the poor girl if they don't get the money by that time. You will get your pay of {reg8} yen when you bring the girl safely back here.", 'kidnapped_girl_quest_brief', [
      (quest_get_slot, ':var_0', 'qst_kidnapped_girl', 1),
      (str_store_party_name, 4, ':var_0'),
      (quest_get_slot, reg8, 'qst_kidnapped_girl', 22),
      (quest_get_slot, reg12, 'qst_kidnapped_girl', 10),
    ]],

  [anyone|plyr, 'kidnapped_girl_quest_brief', [], 'Alright. I will take the ransom money to the bandits and bring back the girl.', 'kidnapped_girl_quest_taken', [
      (set_spawn_radius, 4),
      (quest_get_slot, ':var_0', 'qst_kidnapped_girl', 1),
      (quest_get_slot, ':var_1', 'qst_kidnapped_girl', 10),
      (spawn_around_party, ':var_0', 'pt_bandits_awaiting_ransom'),
      (assign, ':var_2', reg0),
      (quest_set_slot, 'qst_kidnapped_girl', 8, ':var_2'),
      (party_set_ai_behavior, ':var_2', 0),
      (party_set_ai_object, ':var_2', 'p_main_party'),
      (party_set_flags, ':var_2', 65536, 0),
      (call_script, 'script_troop_add_gold', 'trp_player', ':var_1'),
      (assign, reg12, ':var_1'),
      (str_store_troop_name, 1, '$g_talk_troop'),
      (str_store_party_name_link, 4, '$g_encountered_party'),
      (str_store_party_name_link, 3, ':var_0'),
      (setup_quest_text, 'qst_kidnapped_girl'),
      (str_store_string, 2, '@Guildmaster of {s4} gave you {reg12} yen to pay the ransom of a girl kidnapped by bandits. You are to meet the bandits near {s3} and pay them the ransom fee. After that you are to bring the girl back to {s4}.'),
      (call_script, 'script_start_quest', 'qst_kidnapped_girl', '$g_talk_troop'),
    ]],

  [anyone, 'kidnapped_girl_quest_taken', [], "Good. I knew we could trust you at this. Here is the ransom money, {reg12} yen. Count it before taking it. And please, don't attempt to do anything rash. Keep in mind that the girl's well being is more important than anything else...", 'close_window', []],

  [anyone|plyr, 'kidnapped_girl_quest_brief', [], "Sorry. I don't have time for this right now.", 'merchant_quest_stall', []],

  [trp_kidnapped_girl, 'start', [
      (eq, '$talk_context', 10),
    ], "Thank you so much for bringing me back!  I can't wait to see my family. Good-bye.", 'close_window', [
      (remove_member_from_party, 'trp_kidnapped_girl'),
      (quest_set_slot, 'qst_kidnapped_girl', 11, 4),
    ]],

  [trp_kidnapped_girl|plyr, 'kidnapped_girl_liberated_map', [], 'Yes. Come with me. We are going home.', 'kidnapped_girl_liberated_map_2a', []],

  [trp_kidnapped_girl, 'kidnapped_girl_liberated_map_2a', [
      (neg|party_can_join),
    ], 'Unfortunately. You do not have room in your party for me.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [trp_kidnapped_girl, 'kidnapped_girl_liberated_map_2a', [], 'Oh really? Thank you so much!', 'close_window', [
      (party_join),
      (quest_set_slot, 'qst_kidnapped_girl', 11, 3),
      (assign, '$g_leave_encounter', 1),
    ]],

  [trp_kidnapped_girl|plyr, 'kidnapped_girl_liberated_map', [], "Wait here a while longer. I'll come back for you.", 'kidnapped_girl_liberated_map_2b', []],

  [trp_kidnapped_girl, 'kidnapped_girl_liberated_map_2b', [], 'Oh, please {sir/madam}, do not leave me here all alone!', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [trp_kidnapped_girl, 'start', [], 'Oh {sir/madam}. Thank you so much for rescuing me. Will you take me to my family now?', 'kidnapped_girl_liberated_map', []],

  [trp_kidnapped_girl|plyr, 'kidnapped_girl_liberated_battle', [], 'Yes. Come with me. We are going home.', 'kidnapped_girl_liberated_battle_2a', []],

  [trp_kidnapped_girl, 'kidnapped_girl_liberated_battle_2a', [
      (neg|hero_can_join, 'p_main_party'),
    ], 'Unfortunately. You do not have room in your party for me.', 'kidnapped_girl_liberated_battle_2b', []],

  [trp_kidnapped_girl, 'kidnapped_girl_liberated_battle_2a', [], 'Oh really? Thank you so much!', 'close_window', [
      (party_add_members, 'p_main_party', 'trp_kidnapped_girl', 1),
      (quest_set_slot, 'qst_kidnapped_girl', 11, 3),
    ]],

  [trp_kidnapped_girl|plyr, 'kidnapped_girl_liberated_battle', [], "Wait here a while longer. I'll come back for you.", 'kidnapped_girl_liberated_battle_2b', []],

  [trp_kidnapped_girl, 'kidnapped_girl_liberated_battle_2b', [], 'Oh, please {sir/madam}, do not leave me here all alone!', 'close_window', [
      (add_companion_party, 'trp_kidnapped_girl'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [trp_kidnapped_girl, 'start', [], 'Can I come with you now?', 'kidnapped_girl_liberated_map', []],

  [131087, 'start', [
      (quest_slot_eq, 'qst_kidnapped_girl', 11, 0),
    ], 'Are you the one that brought the ransom? Quick, give us the money now.', 'bandits_awaiting_ransom_intro_1', [
      (quest_set_slot, 'qst_kidnapped_girl', 11, 1),
    ]],

  [131087, 'start', [
      (quest_slot_eq, 'qst_kidnapped_girl', 11, 1),
    ], 'You came back? Quick, give us the money now.', 'bandits_awaiting_ransom_intro_1', []],

  [196623, 'bandits_awaiting_ransom_intro_1', [
      (store_troop_gold, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_kidnapped_girl', 10),
      (ge, ':var_0', ':var_1'),
    ], 'Here, take the money. Just set the girl free.', 'bandits_awaiting_ransom_pay', []],

  [131087, 'bandits_awaiting_ransom_pay', [], "Heh. You've brought the money all right. You can take the girl now. It was a pleasure doing business with you...", 'close_window', [
      (quest_get_slot, ':var_0', 'qst_kidnapped_girl', 10),
      (quest_get_slot, ':var_1', 'qst_kidnapped_girl', 8),
      (quest_get_slot, ':var_2', 'qst_kidnapped_girl', 1),
      (troop_remove_gold, 'trp_player', ':var_0'),
      (remove_member_from_party, 'trp_kidnapped_girl', ':var_1'),
      (set_spawn_radius, 1),
      (spawn_around_party, ':var_1', 'pt_kidnapped_girl'),
      (assign, ':var_3', reg0),
      (party_set_ai_behavior, ':var_3', 0),
      (party_set_flags, ':var_3', 65536, 0),
      (quest_set_slot, 'qst_kidnapped_girl', 11, 2),
      (party_set_ai_behavior, ':var_1', 1),
      (party_set_ai_object, ':var_1', ':var_2'),
      (party_set_flags, ':var_1', 65536, 0),
      (add_gold_to_party, ':var_0', ':var_1'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'bandits_awaiting_ransom_intro_1', [], 'No way! You release the girl first.', 'bandits_awaiting_ransom_b', []],

  [anyone, 'bandits_awaiting_ransom_b', [], 'You fool! Stop playing games and give us the money! ', 'bandits_awaiting_ransom_b2', []],

  [anyone|plyr, 'bandits_awaiting_ransom_b2', [
      (store_troop_gold, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_kidnapped_girl', 10),
      (ge, ':var_0', ':var_1'),
    ], "All right. Here's your money. Let the girl go now.", 'bandits_awaiting_ransom_pay', []],

  [anyone|plyr, 'bandits_awaiting_ransom_b2', [], 'I had left the money in a safe place. Let me go fetch it.', 'bandits_awaiting_ransom_no_money', []],

  [anyone, 'bandits_awaiting_ransom_no_money', [], 'Are you testing our patience or something?  Go and bring that money here quickly.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'bandits_awaiting_ransom_b2', [], 'I have no intention to pay you anything. I demand that you release the girl now!', 'bandits_awaiting_ransom_fight', []],

  [anyone, 'bandits_awaiting_ransom_fight', [], "You won't be demanding anything when you're dead.", 'close_window', [
      (encounter_attack),
    ]],

  [131087, 'start', [
      (quest_slot_ge, 'qst_kidnapped_girl', 11, 2),
    ], "What's it? You have given us the money. We have no more business.", 'bandits_awaiting_remeet', []],

  [anyone|plyr, 'bandits_awaiting_remeet', [], "Sorry to bother you. I'll be on my way now.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'bandits_awaiting_remeet', [], "We have one more business. You'll give the money back to me.", 'bandits_awaiting_remeet_2', []],

  [anyone, 'bandits_awaiting_remeet_2', [], 'Oh, that business! Of course. Let us get down to it.', 'close_window', [
      (encounter_attack),
    ]],

  [131088, 'start', [], 'Oh {sir/madam}. Thank you so much for rescuing me. Will you take me to my family now?', 'kidnapped_girl_encounter_1', []],

  [anyone|plyr, 'kidnapped_girl_encounter_1', [], "Yes. Come with me. I'll take you home.", 'kidnapped_girl_join', []],

  [anyone, 'kidnapped_girl_join', [
      (neg|party_can_join),
    ], 'Unfortunately. You do not have room in your party for me.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'kidnapped_girl_join', [], 'Oh, thank you so much!', 'close_window', [
      (party_join),
      (quest_set_slot, 'qst_kidnapped_girl', 11, 3),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'kidnapped_girl_encounter_1', [], "Wait here a while longer. I'll come back for you.", 'kidnapped_girl_wait', []],

  [anyone, 'kidnapped_girl_wait', [], 'Oh, please {sir/madam}, do not leave me here all alone!', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone|plyr, 'merchant_quest_about_job_2', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_kidnapped_girl'),
      (quest_slot_eq, 'qst_kidnapped_girl', 11, 3),
      (neg|main_party_has_troop, 'trp_kidnapped_girl'),
    ], 'Unfortunately I lost the girl on the way here...', 'lost_kidnapped_girl', []],

  [anyone, 'lost_kidnapped_girl', [], 'Oh no! How am I going to tell this to my friend?', 'lost_kidnapped_girl_2', []],

  [anyone|plyr, 'lost_kidnapped_girl_2', [], "I'm sorry. I could do nothing about it.", 'lost_kidnapped_girl_3', []],

  [anyone, 'lost_kidnapped_girl_3', [], 'You let me down {playername}. I had trusted you. I will let people know of your incompetence at this task. Also, I want back that {reg8} yen I gave you as the ransom fee.', 'lost_kidnapped_girl_4', [
      (quest_get_slot, reg8, 'qst_kidnapped_girl', 10),
      (try_for_parties, ':var_0'),
        (party_count_members_of_type, ':var_1', ':var_0', 'trp_kidnapped_girl'),
        (gt, ':var_1', 0),
        (party_remove_members, ':var_0', 'trp_kidnapped_girl', 1),
        (party_remove_prisoners, ':var_0', 'trp_kidnapped_girl', 1),
      (try_end),
      (call_script, 'script_end_quest', 'qst_kidnapped_girl'),
      (call_script, 'script_change_troop_renown', 'trp_player', -5),
    ]],

  [anyone|plyr, 'lost_kidnapped_girl_4', [
      (store_troop_gold, ':var_0'),
      (quest_get_slot, ':var_1', 'qst_kidnapped_girl', 10),
      (ge, ':var_0', ':var_1'),
    ], 'Of course. Here you are...', 'merchant_quest_about_job_5a', [
      (quest_get_slot, ':var_0', 'qst_kidnapped_girl', 10),
      (troop_remove_gold, 'trp_player', ':var_0'),
    ]],

  [anyone, 'merchant_quest_about_job_5a', [], 'At least you have the decency to return the money.', 'close_window', []],

  [anyone|plyr, 'lost_kidnapped_girl_4', [], "Sorry. I don't have that amount with me.", 'merchant_quest_about_job_5b', []],

  [anyone, 'merchant_quest_about_job_5b', [], 'Do you expect me to believe that? You are going to pay that ransom fee back! Go and bring the money now!', 'close_window', [
      (quest_get_slot, ':var_0', 'qst_kidnapped_girl', 10),
      (val_add, '$debt_to_merchants_guild', ':var_0'),
    ]],

  [anyone, 'merchant_quest_requested', [
      (eq, '$random_merchant_quest_no', 'qst_persuade_lords_to_make_peace'),
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 3),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 4),
      (quest_get_slot, ':var_2', 'qst_persuade_lords_to_make_peace', 2),
      (str_store_troop_name_link, 12, ':var_1'),
      (str_store_troop_name_link, 13, ':var_2'),
      (str_store_faction_name_link, 14, ':var_0'),
      (str_store_faction_name_link, 15, '$g_encountered_party_faction'),
    ], "This war between {s15} and {s14} has brought our town to the verge of ruin. Our caravans get raided before they can reach their destination. Our merchants are afraid to leave the safety of the town walls. And as if those aren't enough, the taxes to maintain the war take away the last bits of our savings. If peace does not come soon, we can not hold on for much longer.", 'merchant_quest_persuade_peace_1', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_1', [], 'You are right. But who can stop this madness called war?', 'merchant_quest_brief', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_1', [], "It is your duty to help the nobles in their war effort. You shouldn't complain about it.", 'merchant_quest_persuade_peace_reject', []],

  [anyone, 'merchant_quest_persuade_peace_reject', [], "Hah. The nobles fight their wars for their greed and their dreams of glory. And it is poor honest folk like us who have to bear the real burden. But you obviously don't want to hear about that.", 'close_window', []],

  [anyone, 'merchant_quest_brief', [
      (eq, '$random_merchant_quest_no', 'qst_persuade_lords_to_make_peace'),
    ], 'There have been attempts to reconcile the two sides and reach a settlement. However, there are powerful lords on both sides whose interests lie in continuing the war. These men urge all others not to heed to the word of sensible men, but to keep fighting. While these leaders remain influential, no peace settlement can be reached.', 'merchant_quest_persuade_peace_3', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_3', [], 'Who are these warmongers who block the way of peace?', 'merchant_quest_persuade_peace_4', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_3', [], 'Who are these lords you speak of?', 'merchant_quest_persuade_peace_4', []],

  [anyone, 'merchant_quest_persuade_peace_4', [], 'They are {s12} from {s15} and {s13} from {s14}. Until they change their mind or lose their influence, there will be no chance of having peace between the two sides.', 'merchant_quest_persuade_peace_5', [
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 3),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 4),
      (quest_get_slot, ':var_2', 'qst_persuade_lords_to_make_peace', 2),
      (str_store_troop_name_link, 12, ':var_1'),
      (str_store_troop_name_link, 13, ':var_2'),
      (str_store_faction_name_link, 14, ':var_0'),
      (str_store_faction_name_link, 15, '$g_encountered_party_faction'),
    ]],

  [anyone|plyr, 'merchant_quest_persuade_peace_5', [], 'What can be done about this?', 'merchant_quest_persuade_peace_6', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_5', [], 'Alas, it seems nothing can be done about it.', 'merchant_quest_persuade_peace_6', []],

  [anyone, 'merchant_quest_persuade_peace_6', [], 'There is a way to resolve the issue. A particularly determined person can perhaps persuade one or both of these lords to accept making peace. And even if that fails, it can be possible to see that these lords are defeated by force and taken prisoner. If they are captive, they will lose their influence and they can no longer oppose a settlement... What do you think? Can you do it?', 'merchant_quest_persuade_peace_7', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_7', [], 'It seems difficult. But I will try.', 'merchant_quest_persuade_peace_8', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_7', [], 'If the price is right, I may.', 'merchant_quest_persuade_peace_8', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_7', [], 'Forget it. This is not my problem.', 'merchant_quest_persuade_peace_8', []],

  [anyone, 'merchant_quest_persuade_peace_8', [], 'Most of the merchants in the town will gladly open up their purses to support such a plan. I think we can collect {reg12} yen between ourselves. We will be happy to reward you with that sum, if you can work this out. Convince {s12} and {s13} to accept a peace settlement, and if either of them proves too stubborn, make sure he falls captive and can not be ransomed until a peace deal is settled.', 'merchant_quest_persuade_peace_9', [
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 4),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 2),
      (str_store_troop_name_link, 12, ':var_0'),
      (str_store_troop_name_link, 13, ':var_1'),
      (quest_get_slot, ':var_2', 'qst_persuade_lords_to_make_peace', 22),
      (assign, reg12, ':var_2'),
    ]],

  [anyone|plyr, 'merchant_quest_persuade_peace_9', [], 'All right. I will do my best.', 'merchant_quest_persuade_peace_10', []],

  [anyone|plyr, 'merchant_quest_persuade_peace_9', [], 'Sorry. I can not do this.', 'merchant_quest_persuade_peace_no', []],

  [anyone, 'merchant_quest_persuade_peace_10', [], 'Excellent. You will have our blessings. I hope you can deal with those two old goats. We will be waiting and hoping for the good news.', 'close_window', [
      (str_store_party_name_link, 4, '$g_encountered_party'),
      (quest_get_slot, ':var_0', 'qst_persuade_lords_to_make_peace', 3),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 4),
      (quest_get_slot, ':var_2', 'qst_persuade_lords_to_make_peace', 2),
      (quest_get_slot, ':var_3', 'qst_persuade_lords_to_make_peace', 22),
      (assign, reg12, ':var_3'),
      (str_store_troop_name_link, 12, ':var_1'),
      (str_store_troop_name_link, 13, ':var_2'),
      (str_store_faction_name_link, 14, ':var_0'),
      (str_store_faction_name_link, 15, '$g_encountered_party_faction'),
      (setup_quest_text, 'qst_persuade_lords_to_make_peace'),
      (str_store_string, 2, '@Guildmaster of {s4} promised you {reg12} yen if you can make sure that {s12} and {s13} no longer pose a threat to a peace settlement between {s15} and {s14}. In order to do that, you must either convince them or make sure they fall captive and remain so until a peace agreement is made.'),
      (call_script, 'script_start_quest', 'qst_persuade_lords_to_make_peace', '$g_talk_troop'),
      (quest_get_slot, ':var_1', 'qst_persuade_lords_to_make_peace', 4),
      (quest_get_slot, ':var_2', 'qst_persuade_lords_to_make_peace', 2),
      (call_script, 'script_report_quest_troop_positions', 'qst_persuade_lords_to_make_peace', ':var_1', 3),
      (call_script, 'script_report_quest_troop_positions', 'qst_persuade_lords_to_make_peace', ':var_2', 4),
    ]],

  [anyone, 'merchant_quest_persuade_peace_no', [], "Don't say no right away. Think about this for some time. If there is a {man/lady} who can manage to do this, it is you.", 'close_window', []],

  [anyone, 'merchant_quest_requested', [
      (eq, '$random_merchant_quest_no', 'qst_deal_with_night_bandits'),
    ], "Do I indeed! There's a bunch of Chinpira infesting this area, and I'm at the end of my rope as to how to deal with them. They've been jumping and bum-shagging people under the cover of night, and then running away as quick as their junkie legs will carry them. We've not been able to catch any of them. They only attack lone students and emos, never daring to show themselves when there's a hardman about. I need someone who can take on these arseholes alone and win. Are you up for it?", 'merchant_quest_deal_with_night_bandits', []],

  [anyone, 'merchant_quest_brief', [
      (eq, '$random_merchant_quest_no', 'qst_deal_with_night_bandits'),
    ], "Do I indeed! There's a bunch of Chinpira infesting this area, and I'm at the end of my rope as to how to deal with them. They've been jumping and bum-shagging people under the cover of night, and then running away as quick as their junkie legs will carry them. We've not been able to catch any of them. They only attack lone students and emos, never daring to show themselves when there's a hardman about. I need someone who can take on these arseholes alone and win. Are you up for it?", 'merchant_quest_deal_with_night_bandits', []],

  [anyone|plyr, 'merchant_quest_deal_with_night_bandits', [], 'Kicking shit out of Chinpira? Sign me up!', 'deal_with_night_bandits_quest_taken', [
      (str_store_party_name_link, 14, '$g_encountered_party'),
      (setup_quest_text, 'qst_deal_with_night_bandits'),
      (str_store_string, 2, '@The Guildmaster of {s14} has asked you to deal with a group of bandits terrorising the streets of {s14}. They only come out at night, and only attack lone travellers on the streets.'),
      (call_script, 'script_start_quest', 'qst_deal_with_night_bandits', '$g_talk_troop'),
    ]],

  [anyone|plyr, 'merchant_quest_deal_with_night_bandits', [], "Nah, mate. Deal with it yoursel'.", 'merchant_quest_stall', []],

  [anyone, 'deal_with_night_bandits_quest_taken', [], "That takes a weight off my shoulders, {playername}. You can expect a fine reward if you come back successful. Just don't get yourself killed, eh?", 'mayor_pretalk', []],

  [anyone, 'merchant_quest_requested', [
      (eq, '$random_merchant_quest_no', 'qst_move_cattle_herd'),
      (quest_get_slot, ':var_0', 'qst_move_cattle_herd', 1),
      (str_store_party_name, 13, ':var_0'),
    ], 'One of the merchants here is looking for herdsmen to take his cattle to the market at {s13}.', 'merchant_quest_brief', []],

  [anyone, 'merchant_quest_brief', [
      (eq, '$random_merchant_quest_no', 'qst_move_cattle_herd'),
      (quest_get_slot, reg8, 'qst_move_cattle_herd', 22),
      (quest_get_slot, ':var_0', 'qst_move_cattle_herd', 1),
      (str_store_party_name, 13, ':var_0'),
    ], "The cattle herd must be at {s13} within 30 days. Sooner is better, much better, but it must be absolutely no later than 30 days. If you can do that, I'd be willing to pay you {reg8} yen for your trouble. Interested?", 'move_cattle_herd_quest_brief', []],

  [anyone|plyr, 'move_cattle_herd_quest_brief', [], 'Aye, I can take the herd to {s13}.', 'move_cattle_herd_quest_taken', [
      (call_script, 'script_create_cattle_herd', '$g_encountered_party', 0),
      (quest_set_slot, 'qst_move_cattle_herd', 8, reg0),
      (str_store_party_name_link, 10, '$g_encountered_party'),
      (quest_get_slot, ':var_0', 'qst_move_cattle_herd', 1),
      (str_store_party_name_link, 13, ':var_0'),
      (quest_get_slot, reg8, 'qst_move_cattle_herd', 22),
      (setup_quest_text, 'qst_move_cattle_herd'),
      (str_store_string, 2, '@Guildmaster of {s10} asked you to move a cattle herd to {s13}. You will earn {reg8} yen in return.'),
      (call_script, 'script_start_quest', 'qst_move_cattle_herd', '$g_talk_troop'),
    ]],

  [anyone|plyr, 'move_cattle_herd_quest_brief', [], 'I am sorry, but no.', 'merchant_quest_stall', []],

  [anyone, 'move_cattle_herd_quest_taken', [], 'Splendid. You can find the herd right outside the town. After you take the animals to {s13}, return back to me and I will give you your pay.', 'mayor_pretalk', []],

  [anyone, 'merchant_quest_requested', [], "I am afraid I can't offer you a job right now.", 'mayor_pretalk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_village_1_elder', 'trp_merchants_end'),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_deliver_cattle'),
      (check_quest_succeeded, ':var_0'),
      (quest_get_slot, reg5, 'qst_deliver_cattle', 10),
    ], 'My good {sir/madam}. Our village is grateful for your help. Thanks to the {reg5} heads of cattle you have brought, we can now raise our own herd.', 'village_elder_deliver_cattle_thank', [
      (add_xp_as_reward, 400),
      (quest_get_slot, ':var_0', 'qst_deliver_cattle', 10),
      (party_set_slot, '$current_town', 45, ':var_0'),
      (call_script, 'script_change_center_prosperity', '$current_town', 4),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 5),
      (call_script, 'script_end_quest', 'qst_deliver_cattle'),
      (call_script, 'script_add_log_entry', 4, 'trp_player', '$current_town', -1, -1),
    ]],

  [anyone, 'village_elder_deliver_cattle_thank', [], 'My good {lord/lady}, please, is there anything I can do for you?', 'village_elder_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_village_1_elder', 'trp_merchants_end'),
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_train_peasants_against_bandits'),
      (check_quest_succeeded, ':var_0'),
      (quest_get_slot, reg5, 'qst_train_peasants_against_bandits', 10),
    ], "Thanks mate. You're a gem.  Now we can kick those bastards arses if they come back.", 'village_elder_train_peasants_against_bandits_thank', [
      (add_xp_as_reward, 400),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 5),
      (call_script, 'script_end_quest', 'qst_train_peasants_against_bandits'),
      (call_script, 'script_add_log_entry', 4, 'trp_player', '$current_town', -1, -1),
    ]],

  [anyone, 'village_elder_train_peasants_against_bandits_thank', [], 'Now, good {sire/lady}, is there anything I can do for you?', 'village_elder_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_village_1_elder', 'trp_merchants_end'),
      (eq, '$g_talk_troop_met', 0),
      (str_store_party_name, 9, '$current_town'),
    ], 'Awright mate, welcome to {s9}. I am the bouncer of this pub.', 'village_elder_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_village_1_elder', 'trp_merchants_end'),
      (eq, '$g_talk_troop_met', 0),
      (str_store_party_name, 9, '$current_town'),
      (party_slot_eq, '$current_town', 7, 'trp_player'),
    ], 'Welcome to {s9}, my {lord/lady}. We were rejoiced by the news that you are the new {lord/lady} of our humble village. I am the village elder and I will be honoured to serve you in any way I can.', 'village_elder_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_village_1_elder', 'trp_merchants_end'),
      (party_slot_eq, '$current_town', 7, 'trp_player'),
    ], 'Ah, pal, you honour our humble pub with your presence.', 'village_elder_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_village_1_elder', 'trp_merchants_end'),
    ], 'Awright mate.', 'village_elder_talk', []],

  [anyone, 'village_elder_pretalk', [], 'Is there anything else I can do for you?', 'village_elder_talk', []],

  [anyone|plyr, 'village_elder_talk', [
      (check_quest_active, 'qst_hunt_down_fugitive'),
      (neg|check_quest_concluded, 'qst_hunt_down_fugitive'),
      (quest_slot_eq, 'qst_hunt_down_fugitive', 1, '$current_town'),
      (quest_get_slot, ':var_0', 'qst_hunt_down_fugitive', 13),
      (call_script, 'script_get_name_from_dna_to_s50', ':var_0'),
      (str_store_string, 4, 50),
    ], 'I am looking for a man by the name of {s4}. I was told he may be hiding here.', 'village_elder_ask_fugitive', []],

  [anyone, 'village_elder_ask_fugitive', [
      (is_currently_night),
    ], "Strangers come and go to our village, {sir/madam}. But I doubt you'll run into him at this hour of the night. You would have better luck during the day.", 'village_elder_pretalk', []],

  [anyone, 'village_elder_ask_fugitive', [], 'Strangers come and go to our village, {sir/madam}. If he is hiding here, you will surely find him if you look around.', 'close_window', []],

  [anyone|plyr, 'village_elder_talk', [
      (store_partner_quest, ':var_0'),
      (ge, ':var_0', 0),
    ], 'About the task you asked of me...', 'village_elder_active_mission_1', []],

  [anyone|plyr, 'village_elder_talk', [
      (ge, '$g_talk_troop_faction_relation', 0),
      (store_partner_quest, ':var_0'),
      (neg|ge, ':var_0', 0),
    ], 'Need any help, mate?', 'village_elder_request_mission_ask', []],

  [anyone|plyr, 'village_elder_talk', [
      (party_slot_eq, '$current_town', 35, 0),
      (neg|party_slot_ge, '$current_town', 39, 1),
    ], "I want to splash some cash. I'm fuckin' loaded!", 'village_elder_trade_begin', []],

  [anyone, 'village_elder_trade_begin', [], 'Excellent mate. Are you looking for booze or burds?', 'village_elder_trade_talk', []],

  [anyone|plyr, 'village_elder_trade_talk', [], 'I want to help the local economy.', 'village_elder_trade', []],

  [anyone, 'village_elder_trade', [], 'We have tons of booze, burds, and pies in the pub. Come in and get comfy.', 'village_elder_pretalk', [
      (change_screen_trade, '$g_talk_troop'),
    ]],

  [anyone|plyr, 'village_elder_trade_talk', [
      (party_slot_eq, '$current_town', 35, 0),
      (neg|party_slot_ge, '$current_town', 39, 1),
      (assign, ':var_0', 0),
      (try_begin),
        (check_quest_active, 'qst_deliver_cattle'),
        (quest_slot_eq, 'qst_deliver_cattle', 1, '$current_town'),
        (assign, ':var_0', 1),
      (try_end),
      (eq, ':var_0', 0),
    ], 'I want to buy your wife and daughters.', 'village_elder_buy_cattle', []],

  [anyone|plyr, 'village_elder_trade_talk', [], "I changed my mind. Everything you've got is shite.", 'village_elder_pretalk', []],

  [anyone|plyr, 'village_elder_talk', [], 'Have you seen any Young Teams or Polis round here, mate?', 'village_elder_ask_enemies', []],

  [anyone, 'village_elder_ask_enemies', [
      (assign, ':var_0', 0),
      (party_get_slot, ':var_1', '$g_encountered_party', 61),
      (store_relation, ':var_2', ':var_1', 'fac_player_supporters_faction'),
      (try_begin),
        (gt, ':var_2', 0),
        (party_slot_ge, '$g_encountered_party', 26, 0),
        (assign, ':var_0', 1),
      (else_try),
        (party_slot_ge, '$g_encountered_party', 26, 30),
        (assign, ':var_0', 1),
      (try_end),
      (eq, ':var_0', 0),
    ], "Sorry, pal. We haven't seen any heavy mobs around here.", 'village_elder_pretalk', []],

  [anyone, 'village_elder_ask_enemies', [], 'Hmm. Let me think about it...', 'village_elder_tell_enemies', [
      (assign, '$temp', 0),
    ]],

  [anyone, 'village_elder_tell_enemies', [
      (assign, ':var_0', '$temp'),
      (assign, ':var_1', 'trp_knight_1_1_wife'),
      (try_for_range, ':var_2', 'trp_kingdom_1_lord', ':var_1'),
        (troop_get_slot, ':var_3', ':var_2', 10),
        (gt, ':var_3', 0),
        (store_troop_faction, ':var_4', ':var_2'),
        (store_relation, ':var_5', ':var_4', 'fac_player_supporters_faction'),
        (neg|ge, ':var_5', 0),
        (store_distance_to_party_from_party, ':var_6', '$g_encountered_party', ':var_3'),
        (neg|ge, ':var_6', 10),
        (call_script, 'script_get_information_about_troops_position', ':var_2', 0),
        (eq, reg0, 1),
        (val_sub, ':var_0', 1),
        (neg|ge, ':var_0', 0),
        (assign, ':var_1', 0),
        (str_store_string, 2, '@He is not commanding any men at the moment.'),
        (assign, ':var_7', 0),
        (assign, ':var_8', 0),
        (party_get_num_companion_stacks, ':var_9', ':var_3'),
        (try_for_range_backwards, ':var_10', 0, ':var_9'),
          (party_stack_get_troop_id, ':var_11', ':var_3', ':var_10'),
          (neg|troop_is_hero, ':var_11'),
          (party_stack_get_size, ':var_12', ':var_3', ':var_10'),
          (party_stack_get_num_wounded, ':var_13', ':var_3', ':var_10'),
          (val_add, ':var_7', ':var_12'),
          (val_add, ':var_8', ':var_13'),
        (try_end),
        (gt, ':var_7', 0),
        (call_script, 'script_round_value', ':var_8'),
        (assign, reg1, reg0),
        (call_script, 'script_round_value', ':var_7'),
        (str_store_string, 2, '@He currently commands {reg0} men{reg1?, of which around {reg1} are wounded:}.'),
      (try_end),
      (eq, ':var_1', 0),
    ], '{s1} {s2}', 'village_elder_tell_enemies', [
      (val_add, '$temp', 1),
    ]],

  [anyone, 'village_elder_tell_enemies', [
      (eq, '$temp', 0),
    ], "No, mate. We haven't seen any heavy mobs round this way for a while.", 'village_elder_pretalk', []],

  [anyone, 'village_elder_tell_enemies', [], 'Well, fair enough.', 'village_elder_pretalk', []],

  [anyone|plyr, 'village_elder_talk', [
      (call_script, 'script_cf_village_recruit_volunteers_cond'),
    ], "Are there any lads from this pub who might want to git stuck intae some battlin'?", 'village_elder_recruit_start', []],

  [anyone|plyr, 'village_elder_talk', [], '[Leave]', 'close_window', []],

  [anyone, 'village_elder_buy_cattle', [
      (party_get_slot, reg5, '$g_encountered_party', 45),
      (gt, reg5, 0),
      (store_item_value, ':var_0', 'itm_cattle_meat'),
      (call_script, 'script_game_get_item_buy_price_factor', 'itm_cattle_meat'),
      (val_mul, ':var_0', reg0),
      (val_div, ':var_0', 50),
      (assign, '$temp', ':var_0'),
      (assign, reg6, ':var_0'),
    ], "Eh... well... I suppose.  I've got {reg5} daughters, each of them worth {reg6} yen. How many do you want?", 'village_elder_buy_cattle_2', []],

  [anyone, 'village_elder_buy_cattle', [], 'Get tae fuck, ya cheeky prick.', 'village_elder_buy_cattle_2', []],

  [anyone|plyr, 'village_elder_buy_cattle_2', [
      (party_get_slot, ':var_0', '$g_encountered_party', 45),
      (ge, ':var_0', 1),
      (store_troop_gold, ':var_1', 'trp_player'),
      (ge, ':var_1', '$temp'),
    ], 'Her over there.', 'village_elder_buy_cattle_complete', [
      (call_script, 'script_buy_cattle_from_village', '$g_encountered_party', 1, '$temp'),
    ]],

  [anyone|plyr, 'village_elder_buy_cattle_2', [
      (party_get_slot, ':var_0', '$g_encountered_party', 45),
      (ge, ':var_0', 2),
      (store_troop_gold, ':var_1', 'trp_player'),
      (store_mul, ':var_2', '$temp', 2),
      (ge, ':var_1', ':var_2'),
    ], 'Them two.', 'village_elder_buy_cattle_complete', [
      (call_script, 'script_buy_cattle_from_village', '$g_encountered_party', 2, '$temp'),
    ]],

  [anyone|plyr, 'village_elder_buy_cattle_2', [
      (party_get_slot, ':var_0', '$g_encountered_party', 45),
      (ge, ':var_0', 3),
      (store_troop_gold, ':var_1', 'trp_player'),
      (store_mul, ':var_2', '$temp', 3),
      (ge, ':var_1', ':var_2'),
    ], "Three of 'em. It's always been a fantasy o' mine.", 'village_elder_buy_cattle_complete', [
      (call_script, 'script_buy_cattle_from_village', '$g_encountered_party', 3, '$temp'),
    ]],

  [anyone|plyr, 'village_elder_buy_cattle_2', [
      (party_get_slot, ':var_0', '$g_encountered_party', 45),
      (ge, ':var_0', 4),
      (store_troop_gold, ':var_1', 'trp_player'),
      (store_mul, ':var_2', '$temp', 4),
      (ge, ':var_1', ':var_2'),
    ], "Four fat whores, pal, and make sure they're drunk.", 'village_elder_buy_cattle_complete', [
      (call_script, 'script_buy_cattle_from_village', '$g_encountered_party', 4, '$temp'),
    ]],

  [anyone|plyr, 'village_elder_buy_cattle_2', [
      (party_get_slot, ':var_0', '$g_encountered_party', 45),
      (ge, ':var_0', 5),
      (store_troop_gold, ':var_1', 'trp_player'),
      (store_mul, ':var_2', '$temp', 5),
      (ge, ':var_1', ':var_2'),
    ], "Five. I feel like doin' an Errol Flynn.", 'village_elder_buy_cattle_complete', [
      (call_script, 'script_buy_cattle_from_village', '$g_encountered_party', 5, '$temp'),
    ]],

  [anyone|plyr, 'village_elder_buy_cattle_2', [], 'Fuck me, look at the state of them!  Forget it, mate.', 'village_elder_pretalk', []],

  [anyone, 'village_elder_buy_cattle_complete', [], 'I will tell their boyfriends to round up the girls and bring them to you, {sir/madam}. I am sure you will be satisfied, lots of times.', 'village_elder_pretalk', []],

  [anyone, 'village_elder_recruit_start', [
      (party_slot_eq, '$current_town', 93, 0),
    ], 'Naw mate. Is there anything else I can get ye?', 'village_elder_talk', []],

  [anyone, 'village_elder_recruit_start', [
      (party_get_slot, ':var_0', '$current_town', 93),
      (party_get_free_companions_capacity, ':var_1', 'p_main_party'),
      (val_min, ':var_0', ':var_1'),
      (assign, '$temp', ':var_0'),
      (assign, reg5, ':var_0'),
      (store_add, reg7, ':var_0', -1),
    ], "I can think of {reg5} lads who don't have electronic tags or curfews yet, and who love the fighting. If you could pay them 10 yen {reg7?each for their Osaka Sake:for his Osaka Sake}. How's that?", 'village_elder_recruit_decision', []],

  [anyone|plyr, 'village_elder_recruit_decision', [
      (party_slot_eq, '$current_town', 93, 0),
    ], 'Fair enough.', 'village_elder_pretalk', [
      (party_set_slot, '$current_town', 93, -1),
    ]],

  [anyone|plyr, 'village_elder_recruit_decision', [
      (assign, ':var_0', '$temp'),
      (ge, ':var_0', 1),
      (store_add, reg7, ':var_0', -1),
    ], 'Tell {reg7?them:him} to get their blades and meet me here in ten minutes.', 'village_elder_pretalk', [
      (call_script, 'script_village_recruit_volunteers_recruit'),
    ]],

  [anyone|plyr, 'village_elder_recruit_decision', [
      (party_slot_ge, '$current_town', 93, 1),
    ], 'No, dinnae bother.', 'village_elder_pretalk', []],

  [anyone, 'village_elder_active_mission_1', [], "Aye, mate, how are you gettin' on?", 'village_elder_active_mission_2', []],

  [anyone|plyr, 'village_elder_active_mission_2', [
      (store_partner_quest, ':var_0'),
      (eq, ':var_0', 'qst_deliver_grain'),
      (quest_get_slot, ':var_1', 'qst_deliver_grain', 10),
      (call_script, 'script_get_troop_item_amount', 'trp_player', 'itm_grain'),
      (assign, ':var_2', reg0),
      (ge, ':var_2', ':var_1'),
      (assign, reg5, ':var_1'),
    ], 'Indeed. I brought you {reg5} packs of wheat.', 'village_elder_deliver_grain_thank', []],

  [anyone, 'village_elder_deliver_grain_thank', [
      (str_store_party_name, 13, '$current_town'),
    ], "My good {lord/lady}. You have saved us from hunger and desperation. We cannot thank you enough, but you'll always be in our prayers. The village of {s13} will not forget what you have done for us.", 'village_elder_deliver_grain_thank_2', [
      (quest_get_slot, ':var_0', 'qst_deliver_grain', 10),
      (troop_remove_items, 'trp_player', 'itm_grain', ':var_0'),
      (add_xp_as_reward, 400),
      (call_script, 'script_change_center_prosperity', '$current_town', 4),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 5),
      (call_script, 'script_end_quest', 'qst_deliver_grain'),
      (call_script, 'script_add_log_entry', 4, 'trp_player', '$current_town', -1, -1),
    ]],

  [anyone, 'village_elder_deliver_grain_thank_2', [], 'My good {lord/lady}, please, is there anything I can do for you?', 'village_elder_talk', []],

  [anyone, 'village_elder_request_mission_ask', [
      (store_partner_quest, ':var_0'),
      (ge, ':var_0', 0),
    ], 'Well, you are already helping us. Did you forget?  Ye should maybe lay off the booze a bit.', 'village_elder_pretalk', []],

  [anyone, 'village_elder_request_mission_ask', [
      (troop_slot_eq, '$g_talk_troop', 20, 1),
    ], "No mate, we're awright.", 'village_elder_pretalk', []],

  [266239, 'village_elder_request_mission_ask', [], 'Eh?', 'village_elder_tell_mission', [
      (call_script, 'script_get_random_quest', '$g_talk_troop'),
      (assign, '$random_quest_no', reg0),
    ]],

  [anyone, 'village_elder_tell_mission', [
      (eq, '$random_quest_no', 'qst_deliver_grain'),
    ], '{My good sir/My good lady}, our village has been going through such hardships lately. The harvest has been bad, and recently some merciless bandits took away our seed grain that we had reserved for the planting season. If we cannot find some grain soon, we will not be able to plant our fields and then we will have nothing to eat for the coming year. If you can help us, we would be indebted to you forever.', 'village_elder_tell_deliver_grain_mission', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (str_store_party_name_link, 3, ':var_0'),
      (quest_get_slot, reg5, '$random_quest_no', 10),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@The elder of the village of {s3} asked you to bring them {reg5} packs of wheat.'),
    ]],

  [anyone|plyr, 'village_elder_tell_deliver_grain_mission', [], 'Hmmm. How much grain do you need?', 'village_elder_tell_deliver_grain_mission_2', []],

  [anyone|plyr, 'village_elder_tell_deliver_grain_mission', [], "I can't be bothered with this. Ask help from someone else.", 'village_elder_deliver_grain_mission_reject', []],

  [anyone, 'village_elder_tell_deliver_grain_mission_2', [
      (quest_get_slot, reg5, '$random_quest_no', 10),
    ], 'I think {reg5} packs of wheat will let us start the planting. Hopefully, we can find charitable people to help us with the rest.', 'village_elder_tell_deliver_grain_mission_3', []],

  [anyone|plyr, 'village_elder_tell_deliver_grain_mission_3', [], 'Then I will go and find you the wheat you need.', 'village_elder_deliver_grain_mission_accept', []],

  [anyone|plyr, 'village_elder_tell_deliver_grain_mission_3', [], "I am afraid I don't have time for this. You'll need to find help elsewhere.", 'village_elder_deliver_grain_mission_reject', []],

  [anyone, 'village_elder_deliver_grain_mission_accept', [], "Thank you, {sir/madam}. We'll be praying for you night and day.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 5),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
    ]],

  [anyone, 'village_elder_deliver_grain_mission_reject', [], 'Yes {sir/madam}, of course. I am sorry if I have bothered you with our troubles.', 'close_window', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'village_elder_tell_mission', [
      (eq, '$random_quest_no', 'qst_train_peasants_against_bandits'),
    ], "Chinpira keep comin' in here causin' trouble. They take our booze and our burds, and refuse to pay fur them, and last week they pulled Wee Tam's pants doon when he was singin' 'My Way' on the karaoke. They waited right till the big climax tae! Our guys are angry that we cannae defend ourselves, but we are only normal folk... With your help, though, I think that some of the people here could fight.  Big Davy especially.", 'village_elder_tell_train_peasants_against_bandits_mission', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (str_store_party_name_link, 13, ':var_0'),
      (quest_get_slot, reg5, '$random_quest_no', 10),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@The elder of the village of {s13} asked you to train {reg5} peasants to fight against local bandits.'),
    ]],

  [anyone|plyr, 'village_elder_tell_train_peasants_against_bandits_mission', [], "I;ll show ye's how it's fuckin' done.", 'village_elder_train_peasants_against_bandits_mission_accept', []],

  [anyone|plyr, 'village_elder_tell_train_peasants_against_bandits_mission', [], 'You cunts are pathetic!  Hahaha. Fuckin FAIL!', 'village_elder_train_peasants_against_bandits_mission_reject', []],

  [anyone, 'village_elder_train_peasants_against_bandits_mission_accept', [], "You will? That;s pure dead brilliant! We would be grateful to you, {sir/madam}. I'll tell the lads to get out in the car park to receive your instructions.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 3),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
    ]],

  [anyone, 'village_elder_train_peasants_against_bandits_mission_reject', [], "Fuck's sake. Sorry I asked.", 'close_window', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'village_elder_tell_mission', [
      (eq, '$random_quest_no', 'qst_deliver_cattle'),
    ], 'Bandits have driven away our cattle. Our pastures are empty. If we had just a few heads of cattle we could start to raise a herd again.', 'village_elder_tell_deliver_cattle_mission', [
      (quest_get_slot, ':var_0', '$random_quest_no', 1),
      (str_store_party_name_link, 3, ':var_0'),
      (quest_get_slot, reg5, '$random_quest_no', 10),
      (setup_quest_text, '$random_quest_no'),
      (str_store_string, 2, '@The elder of the village of {s3} asked you to bring them {reg5} heads of cattle.'),
    ]],

  [anyone|plyr, 'village_elder_tell_deliver_cattle_mission', [], 'How many animals do you need?', 'village_elder_tell_deliver_cattle_mission_2', []],

  [anyone|plyr, 'village_elder_tell_deliver_cattle_mission', [], "I don't have time for this. Ask help from someone else.", 'village_elder_deliver_cattle_mission_reject', []],

  [anyone, 'village_elder_tell_deliver_cattle_mission_2', [
      (quest_get_slot, reg5, '$random_quest_no', 10),
    ], 'I think {reg5} heads will suffice for a small herd.', 'village_elder_tell_deliver_cattle_mission_3', []],

  [anyone|plyr, 'village_elder_tell_deliver_cattle_mission_3', [], 'Then I will bring you the cattle you need.', 'village_elder_deliver_cattle_mission_accept', []],

  [anyone|plyr, 'village_elder_tell_deliver_cattle_mission_3', [], "I am afraid I don't have time for this. You'll need to find help elsewhere.", 'village_elder_deliver_cattle_mission_reject', []],

  [anyone, 'village_elder_deliver_cattle_mission_accept', [], "Thank you, {sir/madam}. We'll be praying for you night and day.", 'close_window', [
      (assign, '$g_leave_encounter', 1),
      (call_script, 'script_change_player_relation_with_center', '$current_town', 3),
      (call_script, 'script_start_quest', '$random_quest_no', '$g_talk_troop'),
    ]],

  [anyone, 'village_elder_deliver_cattle_mission_reject', [], 'Yes {sir/madam}, of course. I am sorry if I have bothered you with our troubles.', 'close_window', [
      (troop_set_slot, '$g_talk_troop', 20, 1),
    ]],

  [anyone, 'village_elder_tell_mission', [], 'Thank you, {sir/madam}, but we do not really need anything right now.', 'village_elder_pretalk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_town_1_merchant', 'trp_town_1_horse_merchant'),
      (party_slot_eq, '$current_town', 7, 'trp_player'),
    ], "Look mate, I'm a security guard, and you're in the wrong place... but I'm on minimum wage, and I've got a bad leg, so I'm not going to stop you if you want to go in there.  You'd have to be daft to want to, though. The place was ovverrun with junkies and squatters till a few months back, but even they won't go in there anymore. Too scared.", 'goods_merchant_talk', []],

  [anyone, 'start', [
      (is_between, '$g_talk_troop', 'trp_town_1_merchant', 'trp_town_1_horse_merchant'),
    ], "Look mate, I'm a security guard, and you're in the wrong place... but I'm on minimum wage, and I've got a bad leg, so I'm not going to stop you if you want to go in there.  You'd have to be daft to want to, though. The place was ovverrun with junkies and squatters till a few months back, but even they won't go in there anymore. Too scared.", 'goods_merchant_talk', []],

  [anyone, 'goods_merchant_pretalk', [], 'Anything else?', 'goods_merchant_talk', []],

  [anyone|plyr, 'goods_merchant_talk', [], "I'm smedgin' oot ma dial, man. Just wandered here by accident, like...", 'goods_trade_requested', []],

  [anyone, 'goods_trade_requested', [], "Ah, a junkie, are ye?  Just so happens I've got a wee sideline. Can't live on the money I make standing here all day, after all...", 'goods_trade_completed', [
      (change_screen_trade),
    ]],

  [anyone, 'goods_trade_completed', [], 'Anything else?', 'goods_merchant_talk', []],

  [anyone|plyr, 'goods_merchant_talk', [], "Why should I no' go in there? Ghosts or somethin'? Woooo! Hahaha. Ya big fearty basturt!", 'trade_info_request', []],

  [anyone|plyr, 'goods_merchant_talk', [], 'Get tae fuck, ya dobber.', 'close_window', []],

  [anyone, 'trade_info_request', [], "No, some kind of weird cult... I once found a homeless guy near here... he was lying just outside the entrance, with his baws in his mooth... Before he died, after he'd spat his baws out, he went and did that total cliche thing of telling me what had happened to him in a fucking cryptic riddle. Honestly, I was embarassed for him. But anyway, the riddle went like this: 'I struck to rise, and dipped into the dark.  I fell, and by this falling found my way. I spun, and by this spinning found my path... and then some durty bastard ripped ma baws aff.' It went something like that, anyway.  So I'd avoid the place.  It's just too tacky if you hear a horror story about a forbidding ruin but still go in anyway...", 'trade_info_request_2', []],

  [anyone|plyr, 'trade_info_request_2', [], 'Whit a load of shite...', 'goods_merchant_pretalk', []],

  [anyone, 'start', [
      (store_conversation_troop, reg1),
      (is_between, reg1, 'trp_town_1_arena_master', 'trp_town_1_armorer'),
      (assign, '$arena_reward_asked', 0),
      (assign, '$arena_tournaments_asked', 0),
      (eq, 1, 0),
    ], '.', 'arena_intro_1', []],

  [anyone, 'start', [
      (store_conversation_troop, reg1),
      (is_between, reg1, 'trp_town_1_arena_master', 'trp_town_1_armorer'),
      (eq, '$arena_master_first_talk', 0),
    ], "Good day friend. If you came to watch the tournaments you came in vain. There won't be a tournament here anytime soon.", 'arena_intro_1', [
      (assign, '$arena_master_first_talk', 1),
    ]],

  [anyone|plyr, 'arena_intro_1', [], 'Tournaments? So they hold the tournaments here...', 'arena_intro_2', []],

  [anyone, 'arena_intro_2', [], "Yes. You should see this place during one of the tournament fights. Everyone from the town and nearby villages comes here. The crowd becomes mad with excitement. Anyway, as I said, there won't be an event here soon, so there isn't much to see. Except, there is an official duel every now and then, and  of course we have melee fights almost every day.", 'arena_intro_3', []],

  [anyone|plyr, 'arena_intro_3', [], 'Tell me about the melee fights.', 'arena_training_melee_intro', []],

  [anyone, 'arena_training_melee_intro', [], 'The fighters and knights get bored waiting for the next tournament, so they have invented the training melee. It is a simple idea really. Fighters jump into the arena with a weapon. There are no rules, no teams. Everyone beats at each other until there is only fighter left standing. Sounds like fun, eh?', 'arena_training_melee_intro_2', []],

  [anyone|plyr, 'arena_training_melee_intro_2', [
      (eq, '$arena_reward_asked', 0),
    ], 'Is there a reward?', 'arena_training_melee_intro_reward', [
      (assign, '$arena_reward_asked', 1),
    ]],

  [anyone, 'arena_training_melee_intro_reward', [
      (assign, reg1, 3),
      (assign, reg11, 5),
      (assign, reg2, 6),
      (assign, reg12, 10),
      (assign, reg3, 10),
      (assign, reg13, 25),
      (assign, reg4, 20),
      (assign, reg14, 60),
      (assign, reg15, 250),
    ], "There is, actually. Some of the wealthy townsmen offer prizes for those fighters who show great skill in the fights. If you can beat {reg1} opponents before going down, you'll earn {reg11} yen. You'll get {reg12} yen for striking down at least {reg2} opponents, {reg13} yen if you can defeat {reg3} opponents, and {reg14} yen if you can survive long enough to beat {reg4} opponents. If you can manage to be the last {man/fighter} standing, you'll earn the great prize of the fights, {reg15} yen. Sounds good, eh?", 'arena_training_melee_intro_2', [
      (assign, '$arena_tournaments_asked', 1),
    ]],

  [anyone, 'arena_training_melee_explain_reward', [
      (assign, reg1, 3),
      (assign, reg11, 5),
      (assign, reg2, 6),
      (assign, reg12, 10),
      (assign, reg3, 10),
      (assign, reg13, 25),
      (assign, reg4, 20),
      (assign, reg14, 60),
      (assign, reg15, 250),
    ], "Some of the wealthy townsmen offer prizes for those fighters who show great skill in the fights. If you can beat {reg1} opponents before going down, you'll earn {reg11} yen. You'll get {reg12} yen for striking down at least {reg2} opponents, {reg13} yen if you can defeat {reg3} opponents, and {reg14} yen if you can survive long enough to beat {reg4} opponents. If you can manage to be the last {man/fighter} standing, you'll earn the great prize of the fights, {reg15} yen. Sounds good, eh?", 'arena_master_melee_pretalk', []],

  [anyone|plyr, 'arena_training_melee_intro_2', [], 'Can I join too?', 'arena_training_melee_intro_3', []],

  [anyone, 'arena_training_melee_intro_3', [], 'Ha ha. You would have to be out of your mind not to. Of course. The melee fights are open to all. Actually there is going to be a fight soon. You can go and hop in if you want to.', 'arena_master_melee_talk', []],

  [anyone, 'start', [
      (store_conversation_troop, reg1),
      (is_between, reg1, 'trp_town_1_arena_master', 'trp_town_1_armorer'),
      (eq, '$g_talk_troop_met', 0),
    ], 'Hello. You seem to be new here. Care to share your name?', 'arena_master_intro_1', []],

  [anyone|plyr, 'arena_master_intro_1', [], 'I am {playername}.', 'arena_master_intro_2', []],

  [anyone, 'arena_master_intro_2', [
      (store_encountered_party, reg2),
      (str_store_party_name, 1, reg2),
    ], 'Well met {playername}. I am the master of the tournaments here at {s1}. Talk to me if you want to join the fights.', 'arena_master_pre_talk', []],

  [266239, 'start', [
      (store_conversation_troop, reg1),
      (is_between, reg1, 'trp_town_1_arena_master', 'trp_town_1_armorer'),
      (eq, '$last_training_fight_town', '$current_town'),
      (store_current_hours, ':var_0'),
      (val_add, ':var_0', -4),
      (neg|ge, ':var_0', '$training_fight_time'),
    ], '.', 'arena_master_fight_result', [
      (assign, '$arena_reward_asked', 0),
    ]],

  [anyone, 'arena_master_fight_result', [
      (eq, '$g_arena_training_won', 0),
      (eq, '$g_arena_training_kills', 0),
    ], "Ha-ha, that's quite the bruise you're sporting. But don't worry; everybody gets trounced once in awhile. The important thing is to pick yourself up, dust yourself off and keep fighting. That's what champions do.", 'arena_master_pre_talk', [
      (assign, '$last_training_fight_town', -1),
    ]],

  [anyone, 'arena_master_fight_result', [
      (eq, '$g_arena_training_won', 0),
      (neg|ge, '$g_arena_training_kills', 3),
      (assign, reg8, '$g_arena_training_kills'),
    ], "Hey, you managed to take down {reg8} opponents. Not bad. But that won't bring you any prize money. Now, if I were you, I would go back there and show everyone what I can do...", 'arena_master_pre_talk', [
      (assign, '$last_training_fight_town', -1),
    ]],

  [anyone, 'arena_master_fight_result', [
      (eq, '$g_arena_training_won', 0),
      (neg|ge, '$g_arena_training_kills', 6),
      (assign, reg8, '$g_arena_training_kills'),
      (assign, reg10, 5),
    ], 'You put up quite a good fight there. Good moves. You definitely show promise. And you earned a prize of {reg10} yen for knocking down {reg8} opponents.', 'arena_master_pre_talk', [
      (call_script, 'script_troop_add_gold', 'trp_player', 5),
      (add_xp_to_troop, 5, 'trp_player'),
      (assign, '$last_training_fight_town', -1),
    ]],

  [anyone, 'arena_master_fight_result', [
      (eq, '$g_arena_training_won', 0),
      (neg|ge, '$g_arena_training_kills', 10),
      (assign, reg8, '$g_arena_training_kills'),
      (assign, reg10, 10),
      (assign, reg12, 6),
    ], 'That was a good fight you put up there. You managed to take down no less than {reg8} opponents. And of course, you earned a prize money of {reg10} yen.', 'arena_master_pre_talk', [
      (call_script, 'script_troop_add_gold', 'trp_player', 10),
      (add_xp_to_troop, 10, 'trp_player'),
      (assign, '$last_training_fight_town', -1),
    ]],

  [anyone, 'arena_master_fight_result', [
      (eq, '$g_arena_training_won', 0),
      (neg|ge, '$g_arena_training_kills', 20),
      (assign, reg8, '$g_arena_training_kills'),
      (assign, reg10, 25),
    ], 'Your performance was amazing! You are without doubt a very skilled fighter. Not everyone can knock down {reg8} people in the fights. Of course you deserve a prize with that performance: {reg10} yen. Nice, eh?', 'arena_master_pre_talk', [
      (call_script, 'script_troop_add_gold', 'trp_player', 25),
      (add_xp_to_troop, 10, 'trp_player'),
      (assign, '$last_training_fight_town', -1),
    ]],

  [anyone, 'arena_master_fight_result', [
      (eq, '$g_arena_training_won', 0),
      (assign, reg8, '$g_arena_training_kills'),
      (assign, reg10, 60),
    ], 'That was damned good fighting, {playername}. You have very good moves, excellent tactics. And you earned a prize of {reg10} yen for knocking down {reg8} opponents.', 'arena_master_pre_talk', [
      (call_script, 'script_troop_add_gold', 'trp_player', 60),
      (add_xp_to_troop, 10, 'trp_player'),
      (assign, '$last_training_fight_town', -1),
    ]],

  [anyone, 'arena_master_fight_result', [
      (assign, reg10, 250),
    ], 'Congratulations champion! Your fight there was something to remember! You managed to be the last fighter standing beating down everyone else. And of course you won the grand prize of the fights: {reg10} yen.', 'arena_master_pre_talk', [
      (call_script, 'script_troop_add_gold', 'trp_player', 250),
      (add_xp_to_troop, 200, 'trp_player'),
      (assign, '$last_training_fight_town', -1),
    ]],

  [anyone, 'start', [
      (store_conversation_troop, reg1),
      (is_between, reg1, 'trp_town_1_arena_master', 'trp_town_1_armorer'),
    ], 'Hello {playername}. Good to see you again.', 'arena_master_pre_talk', [
      (assign, '$arena_reward_asked', 0),
    ]],

  [anyone, 'arena_master_pre_talk', [], 'What would you like to do?', 'arena_master_talk', []],

  [anyone|plyr, 'arena_master_talk', [], 'About the melee fights...', 'arena_master_melee_pretalk', []],

  [anyone|plyr, 'arena_master_talk', [
      (eq, '$arena_tournaments_asked', 0),
    ], 'Will there be a tournament in nearby towns soon?', 'arena_master_ask_tournaments', [
      (assign, '$arena_tournaments_asked', 1),
    ]],

  [anyone|plyr, 'arena_master_talk', [], 'I need to leave now. Good bye.', 'close_window', []],

  [anyone, 'arena_master_ask_tournaments', [], "{reg2?There won't be any tournaments any time soon.:{reg1?Tournaments are:A tournament is} going to be held at {s15}.}", 'arena_master_talk', [
      (assign, ':var_0', 0),
      (try_for_range_backwards, ':var_1', 'p_town_1', 'p_castle_1'),
        (party_slot_ge, ':var_1', 150, 1),
        (val_add, ':var_0', 1),
        (try_begin),
          (eq, ':var_0', 1),
          (str_store_party_name, 15, ':var_1'),
        (else_try),
          (str_store_party_name, 16, ':var_1'),
          (eq, ':var_0', 2),
          (str_store_string, 15, '@{s16} and {s15}'),
        (else_try),
          (str_store_string, 15, '@{s16}, {s15}'),
        (try_end),
      (try_end),
      (try_begin),
        (eq, ':var_0', 0),
        (assign, reg2, 1),
      (else_try),
        (assign, reg2, 0),
        (store_sub, reg1, ':var_0', 1),
      (try_end),
    ]],

  [anyone, 'arena_master_melee_pretalk', [], 'There will be a fight here soon. You can go and jump in if you like.', 'arena_master_melee_talk', []],

  [anyone|plyr, 'arena_master_melee_talk', [], "Good. That's what I am going to do.", 'close_window', [
      (assign, '$last_training_fight_town', '$current_town'),
      (store_current_hours, '$training_fight_time'),
      (assign, '$g_mt_mode', 1),
      (party_get_slot, ':var_0', '$current_town', 16),
      (modify_visitors_at_site, ':var_0'),
      (reset_visitors),
      (store_random_in_range, '$g_player_entry_point', 32, 40),
      (set_visitor, '$g_player_entry_point', 'trp_player'),
      (set_jump_mission, 'mt_arena_melee_fight'),
      (jump_to_scene, ':var_0'),
    ]],

  [anyone|plyr, 'arena_master_melee_talk', [], 'Thanks. But I will give my bruises some time to heal.', 'arena_master_melee_reject', []],

  [anyone, 'arena_master_melee_reject', [], "Good {man/girl}. That's clever of you.", 'arena_master_pre_talk', []],

  [anyone|plyr, 'arena_master_melee_talk', [
      (eq, '$arena_reward_asked', 0),
    ], 'Actually, can you tell me about the rewards again?', 'arena_training_melee_explain_reward', [
      (assign, '$arena_reward_asked', 1),
    ]],

  [trp_galeas, 'start', [], 'Hello {boy/girl}. If you have any prisoners, I will be happy to buy them from you.', 'galeas_talk', []],

  [trp_galeas|plyr, 'galeas_talk', [
      (store_num_regular_prisoners, reg0),
      (ge, reg0, 1),
    ], "Then you'd better bring your purse. I have got prisoners to sell.", 'galeas_sell_prisoners', []],

  [trp_galeas|plyr, 'galeas_talk', [], 'Not this time. Good-bye.', 'close_window', []],

  [trp_galeas, 'galeas_sell_prisoners', [], 'Let me see what you have...', 'galeas_sell_prisoners_2', [
      (change_screen_trade_prisoners),
    ]],

  [trp_galeas, 'galeas_sell_prisoners_2', [], 'You take more prisoners, bring them to me. I will pay well.', 'close_window', []],

  [393226, 'start', [
      (eq, '$talk_context', 2),
      (encountered_party_is_attacker),
    ], 'Warning: This line should never display.', 'bandit_introduce', []],

  [393225, 'start', [
      (eq, '$talk_context', 2),
      (encountered_party_is_attacker),
    ], 'Warning: This line should never display.', 'bandit_introduce', []],

  [anyone, 'bandit_introduce', [
      (store_random_in_range, ':var_0', 11, 15),
      (str_store_string, 11, "@I can smell a fat poof a mile away. Methinks you're arse could do with some kicking, eh?"),
      (str_store_string, 12, "@Gie's money for a tenner bag, or I'll rip yer jaw."),
      (str_store_string, 13, "@Where ye fae? Whit team d'ye support? Ach, nivir mind, I'm gonnae kick fuck oot ye anywey."),
      (str_store_string, 14, "@There's a toll for passin' through this street, mate. Aye, wur cooncil workers, like.  So hand it o'er."),
      (str_store_string_reg, 5, ':var_0'),
    ], '{s5}', 'bandit_talk', [
      (play_sound, 'snd_encounter_bandits'),
    ]],

  [anyone|plyr, 'bandit_talk', [], "Take it oot o' there!", 'close_window', [
      (encounter_attack),
    ]],

  [anyone|plyr, 'bandit_talk', [], "There's no need to fight, chaps. I'm a big snobby cunt with money.", 'bandit_barter', []],

  [anyone, 'bandit_barter', [
      (store_relation, ':var_0', 'fac_player_faction', '$g_encountered_party_faction'),
      (ge, ':var_0', -50),
      (store_mul, '$bandit_tribute', ':var_0', ':var_0'),
      (val_div, '$bandit_tribute', 70),
      (val_add, '$bandit_tribute', 100),
      (val_mul, '$bandit_tribute', 10),
      (assign, reg5, '$bandit_tribute'),
    ], "Money without work, that's our favourite kind. Pay us {reg5} yen and we'll let you be on your way.", 'bandit_barter_2', []],

  [anyone|plyr, 'bandit_barter_2', [
      (store_troop_gold, reg2),
      (ge, reg2, '$bandit_tribute'),
      (assign, reg5, '$bandit_tribute'),
    ], 'Very well, take it.', 'bandit_barter_3a', [
      (troop_remove_gold, 'trp_player', '$bandit_tribute'),
    ]],

  [anyone|plyr, 'bandit_barter_2', [], "I don't have that much money with me", 'bandit_barter_3b', []],

  [anyone, 'bandit_barter_3b', [], "Too bad, mate. I guess we'll just have to sell you doon at Paddy's Market. Take {him/her}, lads!", 'close_window', [
      (encounter_attack),
    ]],

  [anyone, 'bandit_barter', [], "I've heard of you, pal. You kick fuck ootae Chinpira aw the time, and now you expect us to let you go for a yen Nae chance. You're goin' hame in a fuckin' ambulance.", 'close_window', []],

  [anyone, 'bandit_barter_3a', [], "Heh, that wasn't so hard, was it? All right, we'll let you go now. Run along.", 'close_window', [
      (store_current_hours, ':var_0'),
      (val_add, ':var_0', 72),
      (party_set_slot, '$g_encountered_party', 3, ':var_0'),
      (party_ignore_player, '$g_encountered_party', 72),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'start', [
      (eq, '$g_encountered_party_template', 'pt_yamikin_collectors'),
      (assign, reg1, '$g_yamikin_debt'),
    ], "Oi, {playername}! Think you can dodge {reg1} yen of Toichi debt in Osaka? Pay up right now, or we're taking it out of your hide!", 'yamikin_collector_meet', []],

  [anyone|plyr, 'yamikin_collector_meet', [
      (gt, '$g_yamikin_debt', 0),
      (store_troop_gold, ':gold', 'trp_player'),
      (ge, ':gold', '$g_yamikin_debt'),
      (assign, reg1, '$g_yamikin_debt'),
    ], "Here's your {reg1} yen in full. Tear up the note and get out of my sight.", 'yamikin_collector_paid', [
      (troop_remove_gold, 'trp_player', '$g_yamikin_debt'),
      (assign, '$g_yamikin_debt', 0),
      (assign, '$g_yamikin_days_elapsed', 0),
      (assign, '$g_yamikin_overdue', 0),
      (assign, '$g_yamikin_collector_party', 0),
      (remove_party, '$g_encountered_party'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'yamikin_collector_paid', [], "Smart move. Clean slate — come back to the office next time you're short on cash.", 'close_window', []],

  [anyone|plyr, 'yamikin_collector_meet', [
      (gt, '$g_yamikin_debt', 500),
      (store_troop_gold, ':gold', 'trp_player'),
      (ge, ':gold', 500),
    ], "Take 500 yen to cover interest and give me ten more days!", 'yamikin_collector_stall', [
      (troop_remove_gold, 'trp_player', 500),
      (val_sub, '$g_yamikin_debt', 500),
      (assign, '$g_yamikin_days_elapsed', 0),
      (assign, '$g_yamikin_overdue', 0),
      (assign, '$g_yamikin_collector_party', 0),
      (remove_party, '$g_encountered_party'),
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'yamikin_collector_stall', [], "Ten days, not a minute more. Don't make us trace your pager again.", 'close_window', []],

  [anyone|plyr, 'yamikin_collector_meet', [], "Try and collect it yourselves, you loan-shark dogs!", 'bandit_attack', [
      (store_relation, ':var_0', 'fac_player_faction', '$g_encountered_party_faction'),
      (val_sub, ':var_0', 3),
      (val_max, ':var_0', -100),
      (set_relation, 'fac_player_faction', '$g_encountered_party_faction', ':var_0'),
      (party_ignore_player, '$g_encountered_party', 0),
      (party_set_slot, '$g_encountered_party', 3, 0),
    ]],

  [anyone, 'start', [
      (this_or_next|eq, '$g_encountered_party_template', 'pt_mountain_bandits'),
      (eq, '$g_encountered_party_template', 'pt_forest_bandits'),
    ], 'Eh? Whit the fuck dae ye want?', 'bandit_meet', []],

  [anyone|plyr, 'bandit_meet', [], 'I have been trained by Kenny from Consolevania. Prepare to die!', 'bandit_attack', [
      (store_relation, ':var_0', 'fac_player_faction', '$g_encountered_party_faction'),
      (val_sub, ':var_0', 3),
      (val_max, ':var_0', -100),
      (set_relation, 'fac_player_faction', '$g_encountered_party_faction', ':var_0'),
      (party_ignore_player, '$g_encountered_party', 0),
      (party_set_slot, '$g_encountered_party', 3, 0),
    ]],

  [anyone, 'bandit_attack', [
      (store_random_in_range, ':var_0', 11, 15),
      (str_store_string, 11, '@Another fool come to throw {him/her}self on my weapon, eh? Fnarr fnarr!'),
      (str_store_string, 12, "@We're not afraid of you. Time to bust some moves!"),
      (str_store_string, 13, "@That was a mistake. Now I'm going to hold you down and fart on your head."),
      (str_store_string, 14, "@You're fyckin' dead!"),
      (str_store_string_reg, 5, ':var_0'),
    ], '{s5}', 'close_window', []],

  [anyone|plyr, 'bandit_meet', [], 'Sorry, mate. Thought you were somebody else. Nae bother, eh.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [131086, 'start', [
      (quest_slot_eq, 'qst_troublesome_bandits', 8, '$g_encountered_party'),
    ], "You must be fuckin' stupid, mate. We are the hardest bastards you could have run into roond here...", 'troublesome_bandits_intro_1', []],

  [anyone|plyr, 'troublesome_bandits_intro_1', [], 'Heh. For me, you are nothing more than walking baw bags. A guy in {s1} offered me good money to kick your heads in.', 'troublesome_bandits_intro_2', [
      (quest_get_slot, ':var_0', 'qst_troublesome_bandits', 12),
      (str_store_party_name, 1, ':var_0'),
    ]],

  [anyone, 'troublesome_bandits_intro_2', [], "A hardman, eh?! ... Well, we'll see. Get {him/her}! Get {him/her} now!", 'close_window', [
      (encounter_attack),
    ]],

  [131073, 'start', [
      (eq, '$talk_context', 2),
    ], 'Do you want us to follow you?', 'disbanded_troop_ask', []],

  [anyone|plyr, 'disbanded_troop_ask', [], 'Yes. Let us ride together.', 'disbanded_troop_join', []],

  [anyone|plyr, 'disbanded_troop_ask', [], 'No. Not at this time.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'disbanded_troop_join', [
      (neg|party_can_join),
    ], 'Unfortunately. You do not have room in your party for us.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'disbanded_troop_join', [], 'We are at your command.', 'close_window', [
      (party_join),
      (assign, '$g_leave_encounter', 1),
    ]],

  [131074, 'start', [
      (eq, '$talk_context', 2),
    ], 'You will not capture me again. Not this time.', 'enemy_talk_1', []],

  [196610, 'enemy_talk_1', [], "You don't have a chance against me. Give up.", 'enemy_talk_2', []],

  [131074, 'enemy_talk_2', [], 'I will give up when you are dead!', 'close_window', [
      (encounter_attack),
    ]],

  [anyone, 'sell_prisoner_outlaws', [
      (store_troop_kind_count, 0, 'trp_looter'),
      (ge, reg0, 1),
      (assign, reg1, reg0),
      (val_mul, reg1, 10),
      (val_mul, reg2, reg0),
      (val_mul, reg2, 10),
    ], 'Hmmm. 10 yen for each junkie makes {reg1} yen for all {reg0} of them.', 'sell_prisoner_outlaws', [
      (call_script, 'script_troop_add_gold', 'trp_player', reg1),
      (add_xp_to_troop, reg2),
      (remove_member_from_party, 'trp_looter'),
    ]],

  [anyone, 'sell_prisoner_outlaws', [
      (store_troop_kind_count, 0, 'trp_bandit'),
      (ge, reg0, 1),
      (assign, reg1, reg0),
      (val_mul, reg1, 20),
      (assign, reg2, reg0),
      (val_mul, reg2, 20),
    ], "Let me see. You've brought {reg0} arseholes, so 20 yen for each comes up to {reg1} yen.", 'sell_prisoner_outlaws', [
      (call_script, 'script_troop_add_gold', 'trp_player', reg1),
      (add_xp_to_troop, reg2),
      (remove_member_from_party, 'trp_bandit'),
    ]],

  [anyone, 'sell_prisoner_outlaws', [
      (store_troop_kind_count, 0, 'trp_brigand'),
      (ge, reg0, 1),
      (assign, reg1, reg0),
      (val_mul, reg1, 30),
      (assign, reg2, reg0),
      (val_mul, reg2, 30),
    ], "Well well, you've captured {reg0} total twats. Each one is worth 30 yen, so I'll give you {reg1} for them in total.", 'sell_prisoner_outlaws', [
      (call_script, 'script_troop_add_gold', 'trp_player', reg1),
      (add_xp_to_troop, reg2),
      (remove_member_from_party, 'trp_brigand'),
    ]],

  [anyone, 'sell_prisoner_outlaws', [], "I suppose that'll be all, then.", 'close_window', []],

  [anyone|plyr, 'prisoner_chat', [], 'Do not try running away. I will be watching you even if you go for a pish.', 'prisoner_chat_2', []],

  [anyone, 'prisoner_chat_2', [], "Nae bother mate, I swear I won't.", 'close_window', []],

  [anyone, 'start', [
      (party_slot_eq, '$current_town', 7, 'trp_player'),
      (this_or_next|is_between, '$g_talk_troop', 'trp_town_1_weaponsmith', 'trp_town_1_tavernkeeper'),
      (this_or_next|is_between, '$g_talk_troop', 'trp_town_1_armorer', 'trp_town_1_weaponsmith'),
      (is_between, '$g_talk_troop', 'trp_town_1_horse_merchant', 'trp_town_1_mayor'),
    ], "Awright mate. Whit can I do ye for?  Make it quick, I'm due up in Court this efternoon.", 'town_merchant_talk', []],

  [anyone, 'start', [
      (this_or_next|is_between, '$g_talk_troop', 'trp_town_1_weaponsmith', 'trp_town_1_tavernkeeper'),
      (this_or_next|is_between, '$g_talk_troop', 'trp_town_1_armorer', 'trp_town_1_weaponsmith'),
      (is_between, '$g_talk_troop', 'trp_town_1_horse_merchant', 'trp_town_1_mayor'),
    ], 'Awright, mate?  Ye goat sum money tae piss away?', 'town_merchant_talk', []],

  [anyone|plyr, 'town_merchant_talk', [
      (is_between, '$g_talk_troop', 'trp_town_1_weaponsmith', 'trp_town_1_tavernkeeper'),
    ], 'I want tae kill some cunt. Ah need a blade, quickfast, pal.', 'trade_requested_weapons', []],

  [anyone|plyr, 'town_merchant_talk', [
      (is_between, '$g_talk_troop', 'trp_town_1_armorer', 'trp_town_1_weaponsmith'),
    ], 'Ah need some fancy new designer gear - and make it fake!', 'trade_requested_armor', []],

  [anyone|plyr, 'town_merchant_talk', [
      (is_between, '$g_talk_troop', 'trp_town_1_horse_merchant', 'trp_town_1_mayor'),
    ], 'I am thinking of buying a horse.', 'trade_requested_horse', []],

  [anyone, 'trade_requested_weapons', [], "We dinnae sell weapons. Nae chance. The polis would come doon on us like a ton o' bricks... But hiv a wee look at these tools... if you're intae the DIY and that...", 'merchant_trade', [
      (change_screen_trade),
    ]],

  [anyone, 'trade_requested_armor', [], "Of course, pal. You won't find Calvin Klein's made in Govan anywhere else. The labels rarely fall off them, and the dye we use is only mildly neurotoxic.", 'merchant_trade', [
      (change_screen_trade),
    ]],

  [anyone, 'trade_requested_horse', [], "You have a fine eye for horses, {sir/madam}. You won't find better beasts than these anywhere else.", 'merchant_trade', [
      (change_screen_trade),
    ]],

  [anyone, 'merchant_trade', [], 'Whit is it noo?', 'town_merchant_talk', []],

  [anyone|plyr, 'town_merchant_talk', [], 'Haw, mate. Whit are folk bumping their gums aboot noo-adays?', 'merchant_gossip', []],

  [anyone, 'merchant_gossip', [], "A lot of fuckin' rubbish, as usual. Global warming, Celebrity Big Brother, the Iraq war, Susan Boyle - the same auld shite.", 'town_merchant_talk', []],

  [anyone|plyr, 'town_merchant_talk', [], 'Cheerio.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (is_between, '$g_talk_troop', 'trp_town_walker_1', 'trp_tournament_master'),
      (party_slot_eq, '$current_town', 7, 'trp_player'),
    ], 'Whit?', 'town_dweller_talk', [
      (assign, '$welfare_inquired', 0),
      (assign, '$rumors_inquired', 0),
      (assign, '$info_inquired', 0),
    ]],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (is_between, '$g_talk_troop', 'trp_town_walker_1', 'trp_tournament_master'),
    ], "Fuck d'ye want?", 'town_dweller_talk', [
      (assign, '$welfare_inquired', 0),
      (assign, '$rumors_inquired', 0),
      (assign, '$info_inquired', 0),
    ]],

  [anyone|plyr, 'town_dweller_talk', [
      (check_quest_active, 'qst_hunt_down_fugitive'),
      (neg|check_quest_concluded, 'qst_hunt_down_fugitive'),
      (quest_slot_eq, 'qst_hunt_down_fugitive', 1, '$current_town'),
      (quest_get_slot, ':var_0', 'qst_hunt_down_fugitive', 13),
      (call_script, 'script_get_name_from_dna_to_s50', ':var_0'),
      (str_store_string, 4, 50),
    ], 'I am looking for a man by the name of {s4}. I was told he may be hiding here.', 'town_dweller_ask_fugitive', []],

  [anyone, 'town_dweller_ask_fugitive', [], 'Strangers come and go to our village, {sir/madam}. If he is hiding here, you will surely find him if you look around.', 'close_window', []],

  [anyone|plyr, 'town_dweller_talk', [
      (eq, 1, 0),
      (check_quest_active, 'qst_meet_spy_in_enemy_town'),
      (neg|check_quest_succeeded, 'qst_meet_spy_in_enemy_town'),
      (quest_slot_eq, 'qst_meet_spy_in_enemy_town', 1, '$current_town'),
      (str_store_item_name, 5, '$spy_item_worn'),
    ], "Pardon me, but is that a {s5} you're wearing?", 'town_dweller_quest_meet_spy_in_enemy_town_ask_item', []],

  [anyone, 'town_dweller_quest_meet_spy_in_enemy_town_ask_item', [
      (str_store_item_name, 5, '$spy_item_worn'),
      (try_begin),
        (troop_has_item_equipped, '$g_talk_troop', '$spy_item_worn'),
        (str_store_string, 6, '@A {s5}? Well... Yes, I suppose it is. What a strange thing to ask.'),
      (else_try),
        (str_store_string, 6, "@Eh? No, it most certainly is not a {s5}. I'd start questioning my eyesight if I were you."),
      (try_end),
    ], '{s6}', 'town_dweller_talk', []],

  [86015, 'town_dweller_talk', [
      (store_repeat_object, ':var_0'),
      (neg|ge, ':var_0', 4),
      (check_quest_active, 'qst_meet_spy_in_enemy_town'),
      (neg|check_quest_succeeded, 'qst_meet_spy_in_enemy_town'),
      (quest_slot_eq, 'qst_meet_spy_in_enemy_town', 1, '$current_town'),
      (store_add, ':var_1', ':var_0', 'str_secret_sign_1'),
      (str_store_string, 4, ':var_1'),
    ], '{s4}', 'town_dweller_quest_meet_spy_in_enemy_town', [
      (store_repeat_object, ':var_0'),
      (assign, '$temp', ':var_0'),
    ]],

  [anyone, 'town_dweller_quest_meet_spy_in_enemy_town', [
      (call_script, 'script_agent_get_town_walker_details', '$g_talk_agent'),
      (assign, ':var_0', reg0),
      (eq, ':var_0', 3),
      (quest_get_slot, ':var_1', 'qst_meet_spy_in_enemy_town', 10),
      (val_sub, ':var_1', 'str_secret_sign_1'),
      (eq, ':var_1', '$temp'),
      (store_add, ':var_2', ':var_1', 'str_countersign_1'),
      (str_store_string, 4, ':var_2'),
    ], '{s4}', 'town_dweller_quest_meet_spy_in_enemy_town_know', []],

  [anyone, 'town_dweller_quest_meet_spy_in_enemy_town', [], 'Eh? What kind of gibberish is that?', 'town_dweller_quest_meet_spy_in_enemy_town_dont_know', []],

  [anyone|plyr, 'town_dweller_quest_meet_spy_in_enemy_town_dont_know', [], 'Never mind.', 'close_window', []],

  [anyone|plyr, 'town_dweller_quest_meet_spy_in_enemy_town_know', [
      (quest_get_slot, ':var_0', 'qst_meet_spy_in_enemy_town', 6),
      (str_store_troop_name, 4, ':var_0'),
    ], '{s4} sent me to collect your reports. Do you have them with you?', 'town_dweller_quest_meet_spy_in_enemy_town_chat', []],

  [anyone, 'town_dweller_quest_meet_spy_in_enemy_town_chat', [
      (quest_get_slot, ':var_0', 'qst_meet_spy_in_enemy_town', 6),
      (str_store_troop_name, 4, ':var_0'),
    ], "I've been expecting you. Here they are, make sure they reach {s4} intact and without delay.", 'town_dweller_quest_meet_spy_in_enemy_town_chat_2', [
      (call_script, 'script_succeed_quest', 'qst_meet_spy_in_enemy_town'),
      (call_script, 'script_center_remove_walker_type_from_walkers', '$current_town', 3),
    ]],

  [anyone|plyr, 'town_dweller_quest_meet_spy_in_enemy_town_chat_2', [], 'Farewell.', 'close_window', []],

  [anyone|plyr, 'town_dweller_talk', [
      (party_slot_eq, '$current_town', 0, 4),
      (eq, '$info_inquired', 0),
    ], 'Whit can you tell me about this place?', 'town_dweller_ask_info', [
      (assign, '$info_inquired', 1),
    ]],

  [anyone|plyr, 'town_dweller_talk', [
      (party_slot_eq, '$current_town', 0, 3),
      (eq, '$info_inquired', 0),
    ], 'Whit can you tell me about this place?', 'town_dweller_ask_info', [
      (assign, '$info_inquired', 1),
    ]],

  [anyone, 'town_dweller_ask_info', [
      (str_store_party_name, 5, '$current_town'),
      (assign, reg4, 0),
      (try_begin),
        (party_slot_eq, '$current_town', 0, 3),
        (assign, reg4, 1),
      (try_end),
      (str_store_string, 6, '@You might be polis.'),
      (str_clear, 10),
      (try_begin),
        (party_slot_eq, '$current_town', 7, 'trp_player'),
        (str_store_string, 10, '@Sweet.'),
      (else_try),
        (party_get_slot, ':var_0', '$current_town', 7),
        (ge, ':var_0', 0),
        (str_store_troop_name, 7, ':var_0'),
        (store_troop_faction, ':var_1', ':var_0'),
        (str_store_faction_name, 8, ':var_1'),
        (str_store_string, 10, '@Sweet.'),
      (try_end),
      (str_clear, 5),
      (assign, reg20, 0),
      (try_for_range, ':var_2', 'itm_smoked_fish', 'itm_siege_supply'),
        (store_sub, ':var_3', ':var_2', 'itm_smoked_fish'),
        (val_add, ':var_3', 205),
        (party_get_slot, ':var_4', '$g_encountered_party', ':var_3'),
        (ge, ':var_4', 10),
        (str_store_item_name, 3, ':var_2'),
        (try_begin),
          (eq, reg20, 0),
          (str_store_string, 5, 3),
        (else_try),
          (eq, reg20, 1),
          (str_store_string, 5, '@{s3} and {s5}'),
        (else_try),
          (str_store_string, 5, '@{s3}, {s5}'),
        (try_end),
        (val_add, reg20, 1),
      (try_end),
      (str_store_string, 11, '@Fuck.  All.'),
    ], '{s10} {s11}', 'close_window', []],

  [anyone|plyr, 'town_dweller_talk', [
      (party_slot_eq, '$current_town', 0, 4),
      (eq, '$welfare_inquired', 0),
    ], "How's life?", 'town_dweller_ask_situation', [
      (assign, '$welfare_inquired', 1),
    ]],

  [anyone|plyr, 'town_dweller_talk', [
      (party_slot_eq, '$current_town', 0, 3),
      (eq, '$welfare_inquired', 0),
    ], "How's life?", 'town_dweller_ask_situation', [
      (assign, '$welfare_inquired', 1),
    ]],

  [anyone, 'town_dweller_ask_situation', [
      (call_script, 'script_agent_get_town_walker_details', '$g_talk_agent'),
      (assign, ':var_0', reg0),
      (eq, ':var_0', 1),
      (party_slot_eq, '$current_town', 0, 4),
    ], "Shitey...  Huv yet got any money on you?  I'm, like, collecting for charity, ken?", 'town_dweller_poor', []],

  [anyone, 'town_dweller_ask_situation', [
      (call_script, 'script_agent_get_town_walker_details', '$g_talk_agent'),
      (assign, ':var_0', reg0),
      (eq, ':var_0', 1),
    ], "My life is miserable. I've nae job, the bank wants my dojo, the government nicked my pension, and they gave it tae a company that funnelled it through Jersey tae Al Qaeda.  So I'm a bit doon, like.", 'town_dweller_poor', []],

  [anyone|plyr, 'town_dweller_poor', [
      (store_troop_gold, ':var_0', 'trp_player'),
      (ge, ':var_0', 300),
    ], 'Then take this shiny new 20 yen piece. I hope this will help feed and clothe you and your family.', 'town_dweller_poor_paid', [
      (troop_remove_gold, 'trp_player', 20),
    ]],

  [anyone|plyr, 'town_dweller_poor', [], 'Then you must work harder and bear your burden without complaining, as Norman Tebbitt advised.', 'town_dweller_poor_not_paid', []],

  [anyone, 'town_dweller_poor_not_paid', [], 'Aye...ya dick.', 'close_window', []],

  [anyone, 'town_dweller_poor_paid', [], 'You are so kind and generous, like...  I will be sure to tell everyone you are a paedo.', 'close_window', [
      (call_script, 'script_change_player_relation_with_center', '$g_encountered_party', 1),
      (call_script, 'script_agent_get_town_walker_details', '$g_talk_agent'),
      (assign, ':var_0', reg2),
      (call_script, 'script_center_set_walker_to_type', '$g_encountered_party', ':var_0', 2),
    ]],

  [anyone, 'town_dweller_ask_situation', [
      (call_script, 'script_agent_get_town_walker_details', '$g_talk_agent'),
      (assign, ':var_0', reg0),
      (eq, ':var_0', 2),
    ], "Thanks mate.  Noo I've goat enuff fur a boatle o' Osaka Sake.", 'close_window', []],

  [anyone, 'town_dweller_ask_situation', [
      (neg|party_slot_ge, '$current_town', 50, 30),
    ], 'Times are hard. But Our Lord Jesus Christ will soon return.', 'town_dweller_talk', []],

  [anyone, 'town_dweller_ask_situation', [
      (neg|party_slot_ge, '$current_town', 50, 70),
    ], 'Times are hard. The credit crunch has put my summer home into negative equity!', 'town_dweller_talk', []],

  [anyone, 'town_dweller_ask_situation', [], "No' three bad, mate. It was worse in the jail.", 'town_dweller_talk', []],

  [anyone|plyr, 'town_dweller_talk', [
      (eq, '$rumors_inquired', 0),
    ], "Whit's goin' oan these days?", 'town_dweller_ask_rumor', [
      (assign, '$rumors_inquired', 1),
    ]],

  [anyone, 'town_dweller_ask_rumor', [
      (neg|party_slot_ge, '$current_town', 26, -5),
    ], "I heard you're a paedo.", 'town_dweller_talk', []],

  [anyone, 'town_dweller_ask_rumor', [
      (store_mul, ':var_0', '$current_town', 197),
      (val_add, ':var_0', '$g_talk_agent'),
      (call_script, 'script_get_rumor_to_s61', ':var_0'),
      (gt, reg0, 0),
    ], '{s61}', 'town_dweller_talk', []],

  [anyone, 'town_dweller_ask_rumor', [], 'Freddie Mercury was a gay, apparently.', 'town_dweller_talk', []],

  [anyone|plyr, 'town_dweller_talk', [], '[Leave]', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (is_between, '$g_talk_troop', 'trp_novice_fighter', 'trp_tournament_master'),
      (party_slot_eq, '$current_town', 7, 'trp_player'),
    ], "Eh?  Whit d'ye want?", 'player_castle_guard_talk', []],

  [anyone|plyr, 'player_castle_guard_talk', [], 'Whit are ye up tae?', 'player_castle_guard_talk_2', []],

  [anyone, 'player_castle_guard_talk_2', [], "Standin' aboot, rubbing ma back every few seconds.  Fuck d'you care, anywey?", 'player_castle_guard_talk_3', []],

  [anyone|plyr, 'player_castle_guard_talk_3', [], "...I'd cut yer jaw, ya cunt, but this is a new jaiket.", 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (is_between, '$g_talk_troop', 'trp_novice_fighter', 'trp_tournament_master'),
      (is_between, '$g_encountered_party_faction', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
      (eq, '$players_kingdom', '$g_encountered_party_faction'),
      (troop_slot_ge, 'trp_player', 7, 100),
      (str_store_party_name, 10, '$current_town'),
    ], 'Awright?', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 0),
      (is_between, '$g_talk_troop', 'trp_novice_fighter', 'trp_tournament_master'),
      (is_between, '$g_encountered_party_faction', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
    ], "Dinnae interrupt me when I'm standing doin' nothin'.", 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 1),
      (is_between, '$g_talk_troop', 'trp_novice_fighter', 'trp_tournament_master'),
      (is_between, '$g_encountered_party_faction', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
      (party_slot_eq, '$current_town', 7, 'trp_player'),
    ], 'Whit can I do fur ye?', 'hall_guard_talk', []],

  [anyone, 'start', [
      (eq, '$talk_context', 1),
      (is_between, '$g_talk_troop', 'trp_novice_fighter', 'trp_tournament_master'),
      (is_between, '$g_encountered_party_faction', 'fac_player_supporters_faction', 'fac_kingdoms_end'),
    ], "Ah cannae talk tae ye when ah'm this drunk, mate.", 'close_window', []],

  [anyone|plyr, 'hall_guard_talk', [], "Just keep standing here.  It's no' like you'd move if I asked ye tae, anywey. Lazy bastard.", 'hall_guard_duty', []],

  [anyone, 'hall_guard_duty', [], "Aye, yur right. I'll just keep standing here, ocassionally rubbing ma back and thrustin' ma crotch oot.", 'close_window', []],

  [anyone|plyr, 'hall_guard_talk', [], 'I want you to kill this guy fur me.', 'hall_guard_arrest', []],

  [anyone, 'hall_guard_arrest', [], 'Who do you want done, mate?', 'hall_guard_arrest_2', []],

  [anyone|plyr, 'hall_guard_arrest_2', [], 'Osama Bin Laden.', 'close_window', []],

  [anyone|plyr, 'hall_guard_arrest_2', [], 'Gordon Brown.', 'close_window', []],

  [anyone, 'enemy_defeated', [], 'Arggh! I hate this.', 'close_window', []],

  [anyone, 'party_relieved', [], 'Thank you for helping us against those bastards.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (store_encountered_party, reg5),
      (party_get_template_id, reg7, reg5),
      (eq, reg7, 'pt_sea_raiders'),
    ], "You're dead.", 'battle_reason_stated', [
      (play_sound, 'snd_encounter_sea_raiders'),
    ]],

  [anyone, 'member_chat', [], 'Your orders {sir/madam}?', 'regular_member_talk', []],

  [anyone|plyr, 'regular_member_talk', [], 'Tell me about yourself', 'view_regular_char_requested', []],

  [anyone, 'view_regular_char_requested', [], 'Aye {sir/madam}. Let me tell you all there is to know about me.', 'do_regular_member_view_char', [
      (change_screen_view_character),
    ]],

  [anyone, 'do_regular_member_view_char', [], 'Anything else?', 'regular_member_talk', []],

  [anyone|plyr, 'regular_member_talk', [], 'Nothing. Keep moving.', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (gt, '$encountered_party_hostile', 0),
      (encountered_party_is_attacker),
    ], "Ah'd gie in if ah wis you. 'Less ye want yer baws burst...", 'party_encounter_hostile_attacker', [
      (try_begin),
        (eq, '$g_encountered_party_template', 'pt_steppe_bandits'),
        (play_sound, 'snd_encounter_steppe_bandits'),
      (try_end),
    ]],

  [anyone|plyr, 'party_encounter_hostile_attacker', [], "Don't attack! We're pathetic!", 'close_window', [
      (assign, '$g_player_surrenders', 1),
    ]],

  [anyone|plyr, 'party_encounter_hostile_attacker', [], 'We will fuck you up!', 'close_window', []],

  [anyone, 'start', [
      (eq, '$talk_context', 2),
      (neg|encountered_party_is_attacker),
    ], 'Whit is it?', 'party_encounter_hostile_defender', []],

  [anyone|plyr, 'party_encounter_hostile_defender', [], "See this blade?  This blade's goin' right in your fuckin' body!", 'party_encounter_hostile_ultimatum_surrender', []],

  [anyone, 'party_encounter_hostile_ultimatum_surrender', [], '{s43}', 'close_window', [
      (call_script, 'script_lord_comment_to_s43', '$g_talk_troop', 'str_lord_challenged_default'),
    ]],

  [anyone|plyr, 'party_encounter_hostile_defender', [], 'Nothing. Thought ye wir somebody else.', 'close_window', [
      (assign, '$g_leave_encounter', 1),
    ]],

  [anyone, 'start', [], "I'm gonnae kick yoor heid in.", 'battle_reason_stated', []],

  [anyone|plyr, 'battle_reason_stated', [], "Just fuckin' try it.", 'close_window', [
      (encounter_attack),
    ]],

  [anyone, 'start', [], "Hiya. How's it gaun?", 'free', []],

  [anyone|plyr, 'free', [
      (neg|in_meta_mission),
    ], 'Tell me about yourself', 'view_char_requested', []],

  [anyone, 'view_char_requested', [], 'Awright, listen...', 'view_char', [
      (change_screen_view_character),
    ]],

  [anyone, 'view_char', [], 'Anything else?', 'free', []],

  [anyone|plyr, 'end', [], '[Done]', 'close_window', []],

  [anyone|plyr, 'start', [], 'Give in.  Yuv goat nae chance.', 'threaten_1', []],

  [anyone, 'threaten_1', [], "You're dead.", 'end', [
      (encounter_attack),
    ]],

  [anyone|plyr, 'free', [
      (in_meta_mission),
    ], 'Cheerio.', 'close_window', []],

  [anyone|plyr, 'free', [
      (neg|in_meta_mission),
    ], '[Leave in mysterious silence, like a right weirdo]', 'close_window', []],

]
