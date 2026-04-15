import pygame
from OpenGL.GL import *
import numpy as np
import math
import random
from TetrisPiece import TetrisPiece

_pieces = []

def Init():
    global _pieces
    #         color            offsets (dx, dy per block)           pos          axis        speed
    _pieces = [
        # I - Cyan    [][][][]
        [TetrisPiece([0,1,1], [(0,0),(2,0),(4,0),(6,0)]),          (-12, 5,0),  (1,0,0), 40, 0],
        # O - Yellow  [][]
      
        [TetrisPiece([1,1,0], [(0,0),(2,0),(0,-2),(2,-2)]),        ( -4, 5,0),  (1,0,0), 55, 0],
        # T - Purple  [][][]
        
        [TetrisPiece([0.6,0,0.8], [(0,0),(2,0),(4,0),(2,-2)]),     (  4, 5,0),  (1,0,0), 35, 0],
        # S - Green     [][]
       
        [TetrisPiece([0,0.8,0], [(2,0),(4,0),(0,-2),(2,-2)]),      (-12,-4,0),  (1,0,0), 60, 0],
        # Z - Red     [][]
        
        [TetrisPiece([1,0,0], [(0,0),(2,0),(2,-2),(4,-2)]),        ( -4,-4,0),  (1,0,0), 45, 0],
        # J - Blue      []
        
        [TetrisPiece([0,0,1], [(2,0),(2,-2),(0,-4),(2,-4)]),       (  4,-4,0),  (1,0,0), 50, 0],
        # L - Orange  []
      
        [TetrisPiece([1,0.5,0], [(0,0),(0,-2),(0,-4),(2,-4)]),     ( 10, 5,0),  (1,0,0), 30, 0],
    ]

def ProcessEvent(event):
    return False

def Update(deltaTime):
    for p in _pieces:
        p[4] += p[3] * deltaTime    

def Render():
    for piece, pos, axis, speed, angle in _pieces:
        m = glGetDoublev(GL_MODELVIEW_MATRIX)
        glTranslatef(*pos)
        glRotatef(angle, *axis)
        piece.Render()
        glLoadMatrixd(m)