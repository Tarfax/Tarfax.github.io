"""Edited technical breakdowns grounded in the original project write-ups."""
from html import escape

def video(name,caption):
    return f'<figure class="breakdown-media"><video controls loop playsinline preload="none" poster="../assets/breakdowns/{name}.jpg" aria-label="{escape(caption,quote=True)}"><source src="../assets/breakdowns/{name}.mp4" type="video/mp4"></video><figcaption>{caption}</figcaption></figure>'

def image(name,caption):
    return f'<figure class="breakdown-media diagram"><a href="../assets/breakdowns/{name}.png" target="_blank" rel="noopener"><img src="../assets/breakdowns/{name}.png" alt="{escape(caption,quote=True)}" loading="lazy"></a><figcaption>{caption} · Open image for full resolution</figcaption></figure>'

def paragraphs(*items):
    return ''.join(f'<p>{escape(x)}</p>' for x in items)

def section(title,body):
    return (title,body)

BREAKDOWNS={
'pretty-shore':[
 section('AI with needs and memories', paragraphs(
 'The beach has two main types of AI: visitors and lifeguards. I wanted their decisions to reflect what was happening around them, rather than only follow a fixed sequence. The Sims and Prison Architect were important references when designing this system.',
 'I split the behavior across three systems. Fuzzy logic handles decision-making, a task driver performs the chosen tasks in a way similar to a finite state machine, and behavior trees coordinate movement and animations. This made it easier to add behavior as the game developed.')
 +'<div class="technical-flow" aria-label="AI system responsibilities"><span>Needs & thoughts</span><span>Fuzzy decision-making</span><span>Task driver</span><span>Movement & animation</span></div>'
 +video('shore-needs','Beach visitor needs and behavior during play.')
 +paragraphs('Decisions are influenced by needs and a thought system. Thoughts work like temporary buffs or debuffs: witnessing a drowning can make a visitor unhappy and more likely to leave, while saving someone can improve a lifeguard’s mood and willingness to work. The system included 20 behaviors, four needs and 16 thoughts. Lifeguards also used vision sensing to detect drowning visitors.')
 +'<details class="technical-detail"><summary>Task transitions and the hidden work between behaviors</summary>'
 +paragraphs('The visitor flowchart shows six main activities, but each activity needs supporting tasks. Moving to the right position is a task of its own. During a rescue, a “Being Saved” task holds the visitor in place until the lifeguard puts them in the medical tent. Those intermediate tasks are important even though they are easy to overlook in a high-level diagram.')
 +image('shore-ai-flowchart','Original beach visitor behavior flowchart.')
 +video('shore-lifeguard','Lifeguard movement and behavior demonstration.')
 +'<p class="code-links"><a class="text-link" href="https://github.com/Tarfax/PortfolioProjects/blob/699420bbdf5cf84e11a51bb35999d81b96210f95/PrettyShore_Source/AI/AIVisitor/AIVisitor_Controller.cpp">Read visitor controller code</a> <a class="text-link" href="https://github.com/Tarfax/PortfolioProjects/blob/master/PrettyShore_Source/AI/AILifeguard/AILifeGuard_Controller.cpp">Read lifeguard controller code</a></p></details>'),
 section('A grid for buildings and visitors',paragraphs(
 'Buildings needed reliable placement checks, and the AI needed to know which parts of the beach were occupied. I used a tile map stored as a two-dimensional array. Looking up a tile tells the system whether a position is available without depending on physics-based collision detection.',
 'The same underlying data serves more than placement: visitors can use it to find somewhere to put their towel. Connecting these systems through the grid meant the AI could respond to the layout the player created.')
 +'<div class="media-pair">'+video('shore-grid-valid','Placement grid: a building can be placed here.')+video('shore-grid-invalid','Placement grid: occupied tiles prevent placement.')+'</div>'
 +paragraphs('I separated preview data from the functional building. A “dummy building” holds a reference to the real building and the mesh used for the placement preview. When the player confirms, the preview is replaced by the actual building and its functionality. A list of those data entries also populates the building buttons, so the UI designer can add buildings through data rather than rebuilding the menu.')),
 section('Player interactions',paragraphs(
 'The player can place and destroy buildings, select buildings and visitors, hire lifeguards and pick lifeguards up again. The difficult part was making these actions coexist: starting a new action has to clear the previous selection and return open UI and buttons to the correct state.',
 'I co-created the interaction controller in Blueprints and later translated it to C++. As its graph grew, I wanted more control over the implementation and found the larger Blueprint harder to manage. Camera movement remained separate and was created by Leon Thulin.')
 +video('shore-selection','Placing a building and selecting objects on the beach.')
 +'<details class="technical-detail"><summary>Edge cases I had to consider</summary>'
 +paragraphs('Placement needs both confirm and cancel paths, along with checks for money, blocking buildings and visitors beneath the preview. Path construction also supports holding and dragging. Picking up a lifeguard needs to handle the player changing their mind and opening another menu before placing them down.',
 'When hiring or placing buildings, selectable-object ray traces need to be disabled so those interactions do not compete with the active action. These small state changes were as important as the main interaction itself. Teodor Huldt designed the UI and Daniel Redelius programmed it.')
 +'<div class="media-pair">'+video('shore-hiring','Hiring and picking up a lifeguard.')+video('shore-build-over-visitor','Handling building placement over a beach visitor.')+'</div></details>'),
 section('Animation and time of day',paragraphs(
 'We did not have an animator, so I sourced and combined more than 100 Mixamo animations. I randomized eight walking styles and used animation to make visitors feel like different people, often with a comedic tone.',
 'Animation requests and completion use events. Gameplay or a behavior tree requests an animation, then the animation Blueprint signals when it finishes or returns to its normal movement state. This lets the system wait for visual actions rather than treating them as unrelated effects.')
 +'<details class="technical-detail"><summary>Animation setup and building feedback</summary>'+image('shore-animation-tree','Original animation state machine.')+paragraphs('I also animated building placement, adding smoke when a building lands for a more playful effect.')+video('shore-building-animation','Building placement animation and smoke feedback.')+'</details>'
 +'<h3>Lighting that designers can preview</h3>'
 +paragraphs('Leon Thulin wrote the first day/night implementation and Carolina Dunge created lighting setups. I merged their work into a cycle with dawn, day, dusk and night presets. A fifth light setup is used for the active rendering, with values interpolated between the four reference setups as time advances.',
 'I also built a tool to move quickly through sun positions and see lighting changes in real time. That made it possible to adjust post-processing and immediately inspect how it behaved across the cycle.')
 +video('shore-lighting','Lamps switching on as the beach moves into night.')
 +'<details class="technical-detail"><summary>View the original lighting tool</summary>'+image('shore-lighting-tool','Day and night rendering tool from the original project.')+'</details>'),
 section('Product ownership and collaboration',paragraphs(
 'Alongside programming, I took on the product owner role: maintaining the game vision, planning priorities and tracking the team’s progress. This was a substantial commitment because the AI already required much of my attention.',
 'I prepared upcoming sprints and worked closely with scrum master Teodor Huldt. Having someone challenge my assumptions helped us consider the project from more than one perspective. My experience across programming, art and design also helped when estimating work across disciplines.',
 'The most valuable technical collaboration was with Hanna Högdin on the AI design. Talking through the behavior and how systems should interact exposed problems before I committed days to implementation. That was a major part of why the AI could keep growing during production.'))
],
'gummy-factory':[
 section('A composable puzzle system',paragraphs(
 'I spent the first two weeks prototyping puzzle ideas alongside the designers. As the puzzles grew, individual objects increasingly needed to communicate: a button might affect a lamp and an elevator, while another puzzle needed two conditions to be met before a door would open.',
 'At the end of the second week, I turned these interactions into a reusable signal system inspired by Minecraft’s redstone. The components were senders, receivers, bridges, AND gates, conditional signals and inverters. That gave us a small set of pieces to combine rather than a new bespoke script for every puzzle.')
 +'<div class="technical-flow"><span>Button / sender</span><span>Bridge or gate</span><span>Receiver</span><span>Animation / feedback</span></div>'
 +video('gummy-elevator','A button sends a signal to activate an elevator.')
 +paragraphs('A sender produces the signal; a receiver attaches a behavior to it. A bridge connects one sender to several receivers, while a gate can require multiple signals. For example, one player action can activate a lamp and an elevator, or a door can wait for both a lever and a button to be active.')
 +'<details class="technical-detail"><summary>Another signal-driven interaction</summary>'+video('gummy-chest','A button sends a signal to open a chest.')+'</details>'),
 section('Interactions and feedback',paragraphs(
 'I implemented most puzzle interactions through this system. Receivers could play animations and sounds, activate another part of the puzzle, or call functions in scripts outside the signal system. The point was to keep interaction behavior reusable while allowing very different results.',
 'Wiktor Ravndal built the character controller and implemented the character animations. My signal system determined which animation an interaction should request. Keeping those responsibilities separate let the puzzle logic and character implementation work together.',
 'When two designers became ill, I spent the later part of production adjusting puzzles and levels, adding animation and particle feedback. Having the signal components in place made new combinations easier to test.')),
 section('Inventory and scope',paragraphs(
 'I also created an inventory system so an item collected in one part of a level could be used elsewhere. It supported multiple items and a crafting prototype that combined two items into another.',
 'The final puzzle design did not make use of crafting, so that mechanic was cut. The prototype below shows the work, rather than a claim that crafting shipped in the finished game.')
 +video('gummy-crafting','Early crafting-system prototype; crafting was later cut from the game.')
 +'<details class="technical-detail"><summary>Using inventory with puzzle receivers</summary>'+video('gummy-inventory-door','An inventory item sends a signal to open a door.')+'</details>')
],
'core-control':[
 section('Designer-friendly enemies',paragraphs(
 'The first enemy prototype moved left and right, then stepped down to the next row when it reached the end of its path. Shooting began as a simple timer that spawned a projectile prefab.',
 'As development progressed, the designers wanted control over individual firing frequencies while keeping enemies on a shared timer. They described the behaviors they needed and I built a tool so they could configure them.')
 +image('core-ai-tool','Original enemy behavior configuration tool.')
 +'<details class="technical-detail"><summary>View the original movement pattern</summary>'+image('core-ai-pattern','Enemy movement pattern from the original project.')+'</details>'),
 section('Flexible projectiles',paragraphs(
 'The game revolves around absorbing enemy projectiles and shooting them back, including bouncing shots against walls. Different enemy types needed adjustable projectile behavior, so I used the strategy pattern.',
 'That structure made the projectile variations easier for designers to configure for different enemies. These original clips show three of the projectile variations.')
 +'<div class="media-pair">'+video('core-projectile-1','First projectile variation.')+video('core-projectile-2','Second projectile variation.')+'</div>'
 +'<details class="technical-detail"><summary>Third projectile variation</summary>'+video('core-projectile-3','Third projectile variation.')+'</details>'),
 section('Systems that communicate',paragraphs(
 'I brought a custom event system I had been developing in personal projects into this team project. The AI, projectiles, player, score and UI, platforms and particle system used it to communicate.',
 'Seeing the system used with other programmers was valuable: it was no longer just a personal experiment, but part of how several game systems interacted. That was one of the parts of the project I was most pleased with.')),
 section('A focused two-week production',paragraphs(
 'The first week focused on enemies, projectiles and platforms. In the second, I added enemy and platform animations, particle effects and bug fixes.',
 'The concept combined Arkanoid-like platforms with Space Invaders-like enemies and an absorb-and-return mechanic. Keeping the scope small and using a static camera let designers and artists concentrate on one frame, making the visuals and progression easier to iterate within two weeks.'))
]
}

def render_sections(project):
    sections=BREAKDOWNS.get(project['slug'])
    if sections is None:
        sections=[(title,paragraphs(text)) for title,text in project['sections']]
    return ''.join(f'<section class="case-section" id="section-{n}"><h2>{escape(title)}</h2>{body}</section>' for n,(title,body) in enumerate(sections))
