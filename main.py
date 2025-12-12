import tcod
import encodings.aliases

from engine import Engine
from input_handlers import EventHandler
from entity import Entity
from game_map import GameMap

encodings.aliases.aliases["874"] = "cp874"


def main() -> None:
    screen_width = 80
    screen_height = 60
    
    map_width = 80
    map_height = 55
    
    tileset = tcod.tileset.load_tilesheet(
        "assets/image.png", 32, 8, tcod.tileset.CHARMAP_TCOD
    )
    
    player = Entity(screen_width//2, screen_height//2,"@",(255,255,255))
    npc = Entity(screen_width//2-5, screen_height//2-5,"@", (0,255,0))
    entities = {npc,player}
    
    game_map = GameMap(map_width, map_height)
    engine = Engine(entities=entities,event_handler=EventHandler(),player=player, game_map=game_map)
    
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
            engine.render(root_console, context)
            
            events = tcod.event.wait()
            
            engine.handle_events(events)







if __name__ == "__main__":
    main()