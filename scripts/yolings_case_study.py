"""Yolings portfolio case study, based on development notes and project material."""
from html import escape

NAV=[('overview','Overview & ownership'),('design','Game design decisions'),('abilities','Ability design'),('level-design','Level design approach'),('iteration','Playtesting & iteration'),('interaction','Interaction & feedback'),('architecture','Technical design'),('production','Puzzle production'),('reflection','Reflection')]

def clip(name,caption):
    return f'''<figure class="breakdown-media"><video controls loop playsinline preload="none" poster="../assets/yolings/{name}.jpg" aria-label="{escape(caption,quote=True)}"><source src="../assets/yolings/{name}.mp4" type="video/mp4"></video><figcaption>{caption}</figcaption></figure>'''

def section(slug,title,content):
    return f'<section class="case-section" id="{slug}"><h2>{title}</h2>{content}</section>'

def render_yolings():
    overview=section('overview','Overview & ownership', '''<p class="large">Yolings is a 2.5D puzzle platformer about sacrificing some characters to save the rest. I’m developing it solo in Unreal Engine 5, with core gameplay and architecture implemented in C++.</p><p>Players possess individual Yolings and use self-sacrificing abilities to solve handcrafted puzzles. Saving more characters improves the score. The intended flow is generally calm, with occasional timed solutions.</p><p>My work includes game and puzzle design, gameplay systems, production tools, UI, progression and implementation. The project uses purchased marketplace assets alongside visual effects I create or adapt; those assets are not presented here as original character or environment art.</p><div class="tags"><span>Solo developer</span><span>Game & level design</span><span>Technical design</span><span>C++ / UE5</span><span>In development</span></div>''')

    design=section('design','Game design decisions', '''<h3>Low friction, learned through play</h3><p>I want playing Yolings to feel smooth, intuitive and easy to control. The challenge should come from solving the puzzle. My goal is for players to learn each new mechanic through the game itself rather than through text tutorials.</p><h3>Sacrifice as a resource economy</h3><p>Each ability costs one Yoling, except Portal: a connected pair requires two. Using an ability solves a problem, but also reduces the number of characters available for later decisions and the final score.</p><p>For example, imagine starting with four Yolings and encountering three obstacles. Sacrificing one character at each obstacle leaves only one survivor. The interesting question is whether a different approach could solve those problems with just one sacrifice. This is an illustrative situation, not a walkthrough of a particular level.</p><h3>Completion is only the first solution</h3><p>Levels present a goal at the start, but in my playtests most players have wanted the perfect score rather than simply reaching the completion threshold. That makes the balance between an initial solution and an optimized one important: a better route should feel intentional, rather than like an exploit the designer overlooked.</p><h3>Possession adds a platforming perspective</h3><p>Being able to possess any character at any time is central to Yolings. It lets the player move from considering the group to directly controlling an individual. I think of Yolings as a platform-puzzle game, where Lemmings is more focused on routing and puzzle solving.</p><p>A design risk I am conscious of is repetition: the freedom to possess anyone matters less if controlling each character does not lead to interesting decisions. That is an ongoing consideration as I explore the mechanics and puzzles.</p>''')

    ability_items=[]
    ability_data=[
        ('explode','Explosion',
         'A Yoling detonates after a countdown, sacrificing itself to destroy nearby breakable obstacles and other characters.',
         ['Costs one Yoling per explosion.',
          'Destroys breakable and destructible objects, and kills other characters in range.',
          'Similar to the explosion mechanic in Lemmings.']),
        ('petrify','Petrify',
         'Turns a Yoling into a solid object, sacrificing the character to create a physical part of the puzzle space.',
         ['Costs one Yoling.',
          'Creates a platform that provides access to otherwise unreachable heights.',
          'Makes Yolings turn around when it blocks their path.',
          'Blocks enemies’ line of sight.',
          'Can be stacked to form a staircase.',
          'Holds down a button when petrified on top of it.',
          'Can be destroyed by an explosion.',
          'Similar to the brick-laying and turn-around abilities in Lemmings.']),
        ('portal','Portal',
         'Creates portals that connect two locations, providing another route through the level.',
         ['Costs one Yoling per portal type. At least two are needed for the portals to connect and function.',
          'Teleports objects and characters.',
          'Enemies can enter the portals too.',
          'Can be destroyed by an explosion.',
          'Similar to the portal mechanics in Portal.']),
        ('supercharge','Supercharge',
         'Sacrifices a Yoling to give another a charged state, enabling greater vertical traversal and protection from fall damage.',
         ['Costs one Yoling.',
          'Grants immunity to fall damage.',
          'Lets the charged Yoling keep rising while the jump button is held, for up to five seconds.',
          'Keeps nearby buttons pressed until destroyed or out of reach.',
          'Can be destroyed by an explosion.',
          'Shares a fall-protection role with the parachute ability in Lemmings.']),
        ('mind-control','Mind Control',
         'Lets a Yoling take control of the closest enemy and use its abilities to interact with the level.',
         ['Costs one Yoling per use.',
          'Only one Mind Control can be active at a time.',
          'Targets the closest enemy.',
          'Similar to Mind Control in Abe’s Oddysee.'])
    ]
    for name,title,behavior,points in ability_data:
        rules='<ul>'+''.join(f'<li>{escape(point)}</li>' for point in points)+'</ul>'
        if name=='mind-control':
            enemy_points=[
                'Activates buttons by standing on them.',
                'Can attack and kill other characters.',
                'Can lure enemies with the Whistle ability.',
                'Cannot jump; movement is horizontal only.',
                'Other enemies recognize the controlled enemy and will kill it on sight.',
                'When released from possession, the enemy explodes into gore. The controlling Yoling also explodes, with a different effect.'
            ]
            rules+='<h3>Controlling an enemy</h3><ul>'+''.join(f'<li>{escape(point)}</li>' for point in enemy_points)+'</ul>'
        ability_items.append(f'<details class="ability-study"><summary>{title}</summary><p>{behavior}</p>'+clip(name,title+' in action.')+rules+'</details>')
    abilities=section('abilities','Ability design','<p>Every ability changes what the remaining Yolings can do or where they can go. Each use costs one Yoling, except Portal, which needs two for a connected pair. Open an ability to see how it works and the puzzle decisions it introduces.</p>'+''.join(ability_items))

    level=section('level-design','Level design approach', '<h3>Playtest, playtest, playtest.</h3><p>I start with a concept or an idea and try to turn it into a playable level. Once that idea is working, I add obstacles or other elements to make reaching the goal a little harder. Then I playtest to see what works and what does not.</p><p>From there, I might redesign part of the level, add something to increase the difficulty, or remove something that is uninteresting or just gets in the way. I repeat that process as the level develops.</p><h3>Making choices meaningful</h3><p>Each sacrifice should answer a specific question: what problem am I solving? Sometimes the obstacle and the required action are obvious. Elsewhere, the level suggests a possibility without making its execution clear. Working out how to act on that hint is part of the appeal.</p><p>As I add more choices, the puzzle becomes harder to reason through. I use that relationship when exploring how many obstacles, doors and possible actions a level should contain.</p><h3>Keeping Yolings moving</h3><p>A bad puzzle, for me, is one where a single Yoling is left behind with no way to bring it to the goal.</p><p>I also look at how the Yolings flow through the level. If I have to manually move them from one area to another just to keep the group moving, the layout is not working and needs to be redesigned.</p>')

    iteration=section('iteration','Playtesting & iteration', '''<h3>How Supercharge came about</h3><p>Supercharge is one example of how an ability grew out of playtesting. It started with a problem in Petrify, which led me to create a separate ability.</p><p>Originally, a Yoling could land on a petrified character without taking fall damage. In playtests, that behavior was not intuitive. Making the petrified object communicate that property would have required changing its visual appearance.</p><p>Instead, I introduced a separate mechanic: Supercharge. It addresses both the vertical traversal problem and the fall-damage problem, giving those possibilities a different mechanic to explore.</p><div class="iteration-framework"><div><strong>Original behavior</strong><p>Landing on a petrified Yoling prevented fall damage.</p></div><div><strong>Playtest observation</strong><p>Players did not intuitively understand that property.</p></div><div><strong>Design decision</strong><p>Introduce Supercharge rather than redesign Petrify’s appearance around that behavior.</p></div><div><strong>Player response</strong><p>Many playtesters have described Supercharge as their favorite mechanic. This is qualitative feedback.</p></div></div>'''+clip('supercharge','Supercharge: the mechanic introduced to address vertical traversal and fall damage.')+'<h3>Testing the difficulty of a concept</h3><p>I use playtests to judge whether a level is too easy, too hard or close to the intended challenge. My own familiarity with a solution is not enough to tell me how another player will experience it.</p>')

    interaction=section('interaction','Interaction & feedback', '''<h3>Possession as a coordinated state change</h3><p>Possessing a Yoling uses the Ability System and Gameplay Tags to coordinate several systems: camera state, input controls, animation, movement attributes, HUD ability availability and visual effects. A single action therefore changes both how the character behaves and how the player understands control.</p>'''+clip('possession','Possessing and releasing a character: camera, input and visual feedback.')
    +'''<h3>Making control readable</h3><p>Players can switch between looking at the group and controlling one Yoling. My goal is to make that change easy to follow: which character is controlled, how it moves and which actions are available.</p><p>The camera transition, character effects and HUD changes work together to communicate possession. Changing the input controls and movement attributes gives direct control its own feel, while the HUD enables or disables the relevant abilities. This supports my wider goal of teaching through play.</p>'''
    +'''<h3>Restart behavior</h3><p>Restarting broadcasts events that relevant actors respond to: characters and destructible actors are cleared, level statistics reset, the camera changes state, and sound, animation and camera shake provide feedback.</p>'''+clip('restart','Restart sequence: clearing the puzzle and returning to play.')
    +'''<h3>Trying another solution</h3><p>A player might reach the goal and still want to try again to save more Yolings. Restarting is therefore part of exploring a puzzle, as well as recovering from a failed attempt.</p><p>Characters, destructible objects and level statistics all participate in the reset. Each system responds to the restart event, so the reset covers the different parts of the puzzle that an attempt can change.</p>''')

    architecture=section('architecture','Technical design', ''''''
    +'''<h3>Building puzzles with reusable systems</h3><p>The toolkit lets me draft two or three levels in a day. I can spend that time exploring a layout and its interactions, then return later to judge the puzzle with fresh eyes.</p><p>The same abilities have several uses across those layouts. Petrify can create a platform, turn Yolings around, block an enemy’s view or hold a button. Portals transport both characters and objects, including enemies. These shared rules give me different combinations to explore as I build and revise a level.</p><p>The C++ systems provide the underlying behavior, while Blueprints handle asset composition, configuration and connections between reusable components.</p>'''
    +'''<h3>Streaming between puzzles</h3><p>Levels are divided into data, lighting, decoration and puzzle-relevant sublevels. The transition system loads the next level, transitions the player once loading is complete, then unloads the previous level. The setup can be divided further if needed.</p>'''+clip('transition','Level streaming and transition sequence.')
    +'''<h3>Destruction, lighting & sound</h3><p>Destruction uses Chaos by replacing an asset with a Geometry Collection when it explodes. Lumen and exponential height fog contribute to the atmosphere. MetaSounds and reusable Sound Controllers handle sound behavior; during time dilation, controllers adjust pitch using the current time multiplier.</p>'''+clip('sound','Freeze and unfreeze time sound demonstration. Enable audio to hear the pitch change.')
    +'''<h3>Feedback that follows the game state</h3><p>An explosion changes the route through a puzzle. The destruction effect makes that change visible as the obstacle breaks apart. Sound Controllers also respond to the game state: when time slows or freezes, sound pitch follows the time-dilation multiplier.</p><p>Attaching a Sound Controller to an actor lets me reuse that behavior when adding sounds. MetaSounds and the controller handle the pitch response, so I do not have to recreate it for each sound.</p>''')

    production=section('production','Puzzle production', '''<h3>Start with a concept and explore it</h3><p>I usually begin with an idea or concept, then explore it through a level. If the result is too easy, I might add an obstacle or a door and see how that changes the dynamic. Playtesters then help me judge the difficulty.</p><h3>Making levels with my toolkit</h3><p>I have built a toolkit that lets me iterate quickly enough to draft two or three levels in a day. Drafting a level is different from finishing it: I usually return later, when I am no longer thinking about the puzzle in exactly the same way.</p><p>Some levels take much longer because I have not yet found the theme or concept I want to explore. Giving an idea time to develop can lead to a more interesting challenge. The toolkit speeds up construction, but it does not remove the need to think through the design.</p><h3>Scope and unexplored ideas</h3><p>I have not yet cut or rejected a whole idea, though individual mechanics have evolved through testing. There are more ideas I would like to explore than I expect to have time for, so deciding where to spend that time remains part of the work.</p>''')

    reflection=section('reflection','Reflection & next steps', '''<h3>What I’m proud of</h3><p>Supercharge and Mind Control are the abilities I am most proud of. I enjoy how they look and feel in play, and the possibilities they create for exploring puzzle ideas.</p><h3>What needs more attention</h3><p>Petrify and Portal need more work on their appearance and feel. The levels also need more attention to their aesthetics. My next work includes refining those mechanics and the presentation of the spaces around them.</p><p>The central design goal remains the same: intuitive controls and mechanics that players learn through play, with puzzles that reward finding a more efficient solution.</p>''')

    return '''<main id="main"><div class="case-top"><a class="text-link" href="../index.html#work">All projects</a><span>Current project · Solo development</span></div><section class="case-hero"><p class="eyebrow">GAME DESIGN / LEVEL DESIGN / TECHNICAL DESIGN</p><h1>Yolings</h1><p class="large">A 2.5D puzzle platformer about sacrificing some to save the rest.</p><div class="actions case-actions"><a class="button primary" href="#level-design">Level design approach</a><a class="button" href="https://www.youtube.com/watch?v=4jK7TfzzioQ">Watch trailer</a><a class="button" href="https://store.steampowered.com/app/4976180/Yolings/">View on Steam</a></div></section><figure class="case-media"><img class="case-cover" src="../assets/yolings.avif" alt="Yolings puzzle chamber with platforms and a glowing portal"><figcaption>Yolings · Unreal Engine 5 · Developed solo since November 2025</figcaption></figure><div class="case-layout"><aside><p class="eyebrow">IN THIS CASE STUDY</p><nav aria-label="Case study sections">'''+''.join(f'<a href="#{slug}">{title}</a>' for slug,title in NAV)+'''</nav><a class="button" href="https://www.yolings.com/">Official website</a></aside><div class="case-content">'''+overview+design+abilities+level+iteration+interaction+architecture+production+reflection+'''</div></div></main>'''
