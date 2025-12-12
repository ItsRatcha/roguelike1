import tcod
import encodings.aliases

from actions import EscapeAction, MovementAction
from input_handlers import EventHandler
from entity import Entity

encodings.aliases.aliases["874"] = "cp874"


def main() -> None:
    screen_width = 80
    screen_height = 60
    
    
    tileset = tcod.tileset.load_tilesheet(
        "assets/image.png", 32, 8, tcod.tileset.CHARMAP_TCOD
    )
    
    player = Entity(screen_width//2, screen_height//2,"@",(255,255,255))
    npc = Entity(screen_width//2-5, screen_height//2-5,"@", (0,255,0))
    entities = {npc,player}
    
    event_handler = EventHandler()
    
    with tcod.context.new(
        columns=screen_width,
        rows=screen_height,
        tileset=tileset,
        title="title",
        vsync=True,
    ) as context:
        
        root_console = tcod.console.Console(screen_width, screen_height, order="F")
        while True:
            root_console.print(x=npc.x,y=npc.y,string=npc.char,fg=npc.color)
            root_console.print(x=player.x,y=player.y,string=player.char,fg=player.color)
            context.present(root_console)
            
            for event in tcod.event.wait():
                action = event_handler.dispatch(event)
                
                if action is None:
                    continue
                if isinstance(action, MovementAction):
                    player.move(dx=action.dx,dy=action.dy)
                    
                elif isinstance(action,EscapeAction):
                    raise SystemExit
                
            root_console.clear()







if __name__ == "__main__":
    main()