from graphics import Canvas
import math
    
CANVAS_WIDTH = 500
CANVAS_HEIGHT = 300

SMALL_CLOUD_WIDTH = 100
SMALL_CLOUD_HEIGHT = 60

BIG_CLOUD_WIDTH = 130
BIG_CLOUD_HEIGHT = 70

TRUNK_HEIGHT = 80
TRUNK_WIDTH = 20
LEAVES_SIZE = 60

TREE_BOTTOM_Y = CANVAS_HEIGHT - 20 

TRIANGLE_1_WIDTH = 200
TRIANGLE_1_HEIGHT = 350

TRIANGLE_2_WIDTH = 200
TRIANGLE_2_HEIGHT = 300

def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)

    draw_sky(canvas, 0, 0, 'sky blue') #blue sky

    draw_sun(canvas, 190, 70, "#ffd700") #sun

    draw_small_cloud(canvas, 5, 5, 'white') #small cloud
    draw_big_left_mountain(canvas, 0, 220, '#654321')

    draw_small_cloud(canvas, 175, 10, 'white') #small cloud
    draw_big_cloud(canvas, 65, 40, 'white') #big cloud
    draw_small_cloud(canvas, 420, 10, 'white') #small cloud

    draw_big_right_mountain(canvas, 150, 220, '#654321')

    draw_big_cloud(canvas, 295, 30, 'white') #big cloud
#ground
    draw_ground(canvas, 0, 220, '#228B22')
#boy image
    canvas.create_image(275,225,"boy_3_50x75.jpg")
#lake
    draw_lake(canvas, 320, 220, "#00E4FF")

# trees
    draw_tree(canvas, 10, 250)
    draw_tree(canvas, 40, 290)
    draw_tree(canvas, 130, 270)
    draw_tree(canvas, 190, 300)
    draw_tree(canvas, 250, 290)
      


def draw_ground(canvas, x, y, color):
    left_x = x
    top_y = y
    right_x =  CANVAS_WIDTH
    bottom_y = CANVAS_HEIGHT
    canvas.create_rectangle(
        left_x,
        top_y,
        right_x,
        bottom_y,
        color
    )

def draw_sky(canvas, x, y, color):
    """Draws a rectangular sky background from (x, y) extending downward."""

    left_x = x
    top_y = y
    right_x = CANVAS_WIDTH
    bottom_y = CANVAS_HEIGHT
    canvas.create_rectangle(
        left_x,
        top_y,
        right_x,
        bottom_y,
        color
    )

def draw_small_cloud(canvas, x, y, color):
    """
    This function draws one cloud. You can call it and pass in 
    different values of x and y (the location of the cloud) and
    color (the color of the cloud). 
    """
    cloud_bottom_start_y = y + (1/3) * SMALL_CLOUD_HEIGHT
    cloud_bottom_end_y = y + SMALL_CLOUD_HEIGHT
    cloud_top_start_x = x + (1/4) * SMALL_CLOUD_WIDTH
    cloud_top_end_x = x + (3/4) * SMALL_CLOUD_WIDTH
    # Bottom two puffs
    canvas.create_oval(
        x, 
        cloud_bottom_start_y,
        x + (3/4) * SMALL_CLOUD_WIDTH,
        cloud_bottom_end_y,
        color
    )
    canvas.create_oval(
        x + (1/4) * SMALL_CLOUD_WIDTH, 
        cloud_bottom_start_y,
        x + SMALL_CLOUD_WIDTH,
        cloud_bottom_end_y,
        color
    )

    # Top puff
    canvas.create_oval(
        cloud_top_start_x,
        y,
        cloud_top_end_x,
        y + (2/3) * SMALL_CLOUD_HEIGHT,
        color
    )

def draw_big_cloud(canvas, x, y, color):
    """
    This function draws one cloud. You can call it and pass in 
    different values of x and y (the location of the cloud) and
    color (the color of the cloud). 
    """
    cloud_bottom_start_y = y + (1/3) * BIG_CLOUD_HEIGHT
    cloud_bottom_end_y = y + BIG_CLOUD_HEIGHT
    cloud_top_start_x = x + (1/4) * BIG_CLOUD_WIDTH
    cloud_top_end_x = x + (3/4) * BIG_CLOUD_WIDTH
    # Bottom two puffs
    canvas.create_oval(
        x, 
        cloud_bottom_start_y,
        x + (3/4) * BIG_CLOUD_WIDTH,
        cloud_bottom_end_y,
        color
    )
    canvas.create_oval(
        x + (1/4) * BIG_CLOUD_WIDTH, 
        cloud_bottom_start_y,
        x + BIG_CLOUD_WIDTH,
        cloud_bottom_end_y,
        color
    )

    # Top puff
    canvas.create_oval(
        cloud_top_start_x,
        y,
        cloud_top_end_x,
        y + (2/3) * BIG_CLOUD_HEIGHT,
        color
    )

def draw_big_left_mountain(canvas, x, y, color):
    # bottom left
    x1 = x - 30
    y1 = y

    #Bottom Right
    x2 = x1 + CANVAS_WIDTH / 2
    y2 = y1

    # Point 3: Middle
    x3 = x1 + CANVAS_WIDTH / 5
    y3 = (CANVAS_HEIGHT - TRIANGLE_1_HEIGHT)/2

    mountain = canvas.create_polygon(x1, y1, x2, y2, x3, y3)
    canvas.set_fill_color(mountain, color)
    

def draw_big_right_mountain(canvas, x, y, color):
    # bottom left
    x1 = x
    y1 = y

    #Bottom Right
    x2 = x1 + CANVAS_WIDTH
    y2 = y1

    # Point 3: Middle
    x3 = x1 + CANVAS_WIDTH / 3
    y3 = TRIANGLE_2_HEIGHT/10

    mountain = canvas.create_polygon(x1, y1, x2, y2, x3, y3)
    canvas.set_fill_color(mountain, color)


def draw_sun(canvas, x, y, color):
    """Draws a sun centered at (x, y)."""
    sun_radius = 40
    canvas.create_oval(
        x - sun_radius, 
        y - sun_radius, 
        x + sun_radius, 
        y + sun_radius, 
        color
    )

# this code is already provided, but may be I caan play with size of the tree
def draw_tree(canvas, x, y):
    """Draws a tree with a trunk at (x, y) and a leafy crown above it."""
    # Draw trunk
    trunk_left_x = x
    trunk_top_y = y - TRUNK_HEIGHT
    trunk_right_x = x + TRUNK_WIDTH
    trunk_bottom_y = y
    canvas.create_rectangle(trunk_left_x, trunk_top_y, trunk_right_x, trunk_bottom_y, "brown")
    
    # Draw leaves
    leaves_center_x = x + TRUNK_WIDTH / 2
    leaves_center_y = trunk_top_y - LEAVES_SIZE / 2
    leaves_left_x = leaves_center_x - LEAVES_SIZE / 2
    leaves_top_y = leaves_center_y - LEAVES_SIZE / 2
    leaves_right_x = leaves_center_x + LEAVES_SIZE / 2
    leaves_bottom_y = leaves_center_y + LEAVES_SIZE / 2
    canvas.create_oval(leaves_left_x, leaves_top_y, leaves_right_x, leaves_bottom_y, "forest green")


def draw_lake(canvas, x, y, color):
    """Draws a lake at the bottom of the scene."""
    lake_left_x = x
    lake_top_y = y
    lake_right_x = x + CANVAS_WIDTH 
    lake_bottom_y = CANVAS_HEIGHT
    canvas.create_oval(
        lake_left_x,
        lake_top_y,
        lake_right_x,
        lake_bottom_y,
        color
    )

if __name__ == '__main__':
    main()