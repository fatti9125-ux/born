# action list: clip -> (start picture, last picture or None, size, frames, action)
import json,sys
A="2D cartoon animation, hand drawn, bold black outlines, flat cel shading. Static camera, the background does not move. "
C=dict(
ring=('ring',None,'L',73,"An old woman with glasses sits on a bed holding a mobile phone low in her lap with both hands. She waits sadly, then suddenly the phone in her hands buzzes and its screen flashes. She flinches, her shoulders jump, her head bows down and she stares at the phone in her hands with wide eyes. The phone stays low in her lap."),
lift=('ring','lift_b','L',49,"An old woman with glasses sits on a bed with a mobile phone in her lap. She lifts the phone with her right hand, her elbow bends, her arm rises and she puts the phone to her ear and listens."),
listen=('listen2',None,'L',81,"An old woman sits on the edge of her bed with a phone at her ear. She listens, slowly nods her head, breathes, lowers her eyes and blinks. The curtain at the window moves gently."),
talk=('talk6',None,'S',81,"An old woman with a phone at her ear chats happily. Her mouth opens and closes as she speaks, she smiles, nods, tilts her head, looks down and up again and blinks. Her hand keeps holding the phone at her ear. No other hands are visible."),
talk2=('smile',None,'S',65,"An old woman with a phone at her ear opens her eyes and talks, her mouth opens and closes as she speaks, she smiles, nods, shakes her head softly and blinks."),
suno=('suno',None,'S',33,"An old woman with a phone at her ear speaks two short words, her mouth opens wide and closes, her eyebrows rise, she leans forward a little."),
breath1=('breath3',None,'S',49,"An old woman holds a phone to her ear and listens in fear without speaking. Her mouth stays closed. Her eye slowly moves to the side toward the phone, her eyelid trembles, her throat swallows, her hand tightens on the phone."),
breath2=('breath2',None,'L',49,"An old woman sits alone on a bed in a dark room with a phone at her ear. She sits frozen and slowly turns her head a little. The curtains at the moonlit window blow in the wind. The lamp flame flickers."),
breath4=('lift_b',None,'L',49,"An old woman sits frozen on a bed in a dark room with a phone at her ear, listening in fear with her mouth closed. She does not speak. She slowly turns her head and eyes to the right and looks over her shoulder into the dark. The curtains at the moonlit window blow in the wind. The lamp flame flickers."),
khaana=('khaana4',None,'S',49,"An old woman with a phone at her ear asks a tender question, her mouth opens and closes as she speaks, then she stops, lips closed, waiting for an answer with hopeful eyes."),
nahi=('nahi',None,'S',49,"An old woman with a phone at her ear hears a strange voice. Her eyes go wide, her eyebrows rise, her head pulls back, her mouth falls open and her hand trembles."),
sleep=('sleep2',None,'S',57,"An old woman lies in bed under a quilt, one hand on a mobile phone. Her eyelids slowly sink and her eyes close, her head settles into the pillow, the quilt on her chest rises and falls as she breathes, her fingers relax on the phone. The lamp flame flickers."),
photo=('photo3',None,'L',81,"An old woman stands before the framed photograph of her late husband. She slowly raises her hand and touches the picture frame with her fingertips, strokes it and bows her head. The small lamp flame flickers, the marigold garland sways a little. The photograph itself does not move."),
hall=('hall',None,'L',81,"An old man with a white moustache walks from left to right through the corridor with a cane. His legs step one after the other, knees bend, feet lift and land on the floor, the cane taps the floor with each step, his kurta sways."),
rise=('rise_a','rise_b','L',57,"An old man sits in an armchair. He hears the phone, leans forward, pushes himself up with his hands, and stands up slowly with pain, one hand pressing his knee, the other hand takes his cane."),
rise1=('rise_c',None,'S',33,"An old man with a white moustache sits in an armchair. He hears a phone ring, slowly turns his eyes and head to the right toward it, his eyebrows rise, his hand presses on his knee. Slow small movement."),
rise2=('rise_b',None,'L',49,"An old man with a white moustache, bent with pain, holds his cane. He slowly straightens his back, lifts his head, and takes one slow careful step to the right, his foot lifts and lands on the floor, the cane moves forward and taps. Slow movement."),
feet=('feet',None,'S',49,"Close-up of an old man's feet in brown slippers walking to the right with a cane. One foot lifts, moves forward and lands heel first, then the other foot lifts and steps forward, the cane lifts and taps the floor."),
ringfg=('ringfg2',None,'L',73,"An old man far in the background walks with a cane toward the camera and comes closer, step after step. In the foreground a mobile phone on a table vibrates and its screen blinks."),
mkt=('mkt',None,'L',73,"An old woman stands in a busy market with a phone at her ear. She counts with her raised left hand, moving the finger up and down, her lips move silently. People walk past behind her, cloth awnings sway in the wind."),
dcall=('dcall2',None,'S',81,"An old man with a white moustache puts a phone to his ear, catches his breath, smiles and then speaks two words, his mouth opens and closes under the moustache, he nods kindly."),
chair=('chair',None,'L',81,"An old woman in a white saree slowly walks to the left toward the empty armchair, small steps, her feet lift and land on the floor, her saree sways. She reaches the chair, stretches out her hand and lays it on the top of the backrest, then bows her head. The chair stays empty and does not move."),
charge=('charge',None,'L',65,"An old woman places a mobile phone on the shelf of a wardrobe, lets go of it, strokes the folded clothes beside it with her hand, looks at it and smiles sadly. The phone screen glows."),
smile=('smile',None,'S',33,"An old woman with a phone at her ear listens with closed eyes and smiles peacefully, she breathes in and tilts her head."),
cut=('smile','cut_b','S',57,"An old woman takes the phone away from her ear, lowers it in front of her chest, opens her eyes, looks down at it and presses a button with her thumb."),
ask=('ask',None,'L',73,"An old woman holds out a mobile phone to a man and asks him a question, her mouth opens and closes as she speaks, she shakes the phone a little. The man looks away uncomfortably and lowers his eyes."),
papa=('papa',None,'S',81,"A tired man speaks with a forced smile, his mouth opens and closes, he waves his raised hand to calm someone, then he stops speaking, his smile fades and he turns his face away."),
bills=('bills3',None,'S',49,"A man's hand holds a hospital bill by its right edge. Very small slow movement: the fingers lift the edge of the paper a little, the paper bends slightly and sinks back, the thumb slides slowly down along the edge. The pile of papers stays in place, the printed lines do not change."),
bills2=('bills2',None,'S',33,"Two hands drop a paper bill onto the pile and press the fingers on it."),
desk=('desk',None,'L',73,"A tired man sits at a desk at night and writes on a paper with a pen, his hand moves along the line, he stops, rubs his forehead with his other hand and sighs. The hanging lamp sways a little."),
papa2=('papa2',None,'L',73,"A tired man sits at a desk at night. He lays the paper down on the desk, breathes out, his shoulders sink, he closes his eyes, rubs them with his fingers, then raises his head and stares ahead into the dark. The hanging lamp flickers."),
boy=('boy',None,'S',65,"A scared boy lies in bed and holds the blanket up to his nose. His eyes look to the left, then to the right, he blinks, and he slowly pulls the blanket higher. His fingers grip the blanket."),
sim=('sim_a','sim_b','S',49,"A hand holding a small SIM card moves to the left toward the open phone and pushes the card into its slot. The fingers press the card down. The phone lights up."),
)
SZ=dict(L=(1120,480),S=(960,416))
if __name__=='__main__':
    json.dump({k:A+v[4] for k,v in C.items()},open('p_all.json','w'))
    w=sys.argv[2:] or list(C);J=[]
    for k in w:
        b,_,s=k.partition('#');a,l,z,f,_2=C[b];j=dict(n=b+('_s'+s if s else ''),emb=b,img=f'art/k_{a}.png',w=SZ[z][0],h=SZ[z][1],f=f,seed=int(s or 1),sde=0)
        if l: j['last']=f'art/k_{l}.png'
        J.append(j)
    json.dump(J,open(sys.argv[1],'w'));print(len(J),sum(j['f'] for j in J))
