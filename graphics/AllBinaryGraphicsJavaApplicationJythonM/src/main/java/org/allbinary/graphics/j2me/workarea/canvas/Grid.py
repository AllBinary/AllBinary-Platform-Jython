# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.graphics.j2me.workarea.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class Grid(object):

    def _init_fields(self):
        if "grid" not in vars(self): self.grid = None
        self.isGridOn_field = True
        self.isGridPossible_field = False
        self.zoom = 3
        self.isChanged = True

    def __init__(self, *args):
        if len(args) == 0:
            Grid._constructor0(self, *args)
        elif len(args) == 1:
            Grid._constructor1(self, *args)
    

    def _constructor0(self):
        Grid._init_fields(self)
    

    @java_hints(grid="Grid")
    def _constructor1(self, grid):
        Grid._init_fields(self)
        self.grid = grid.grid
        self.showGrid(grid.isGridOn_field)
        self.isGridPossible_field = grid.isGridPossible_field
        self.setZoom(grid.getZoom())
    

    def isGridOn(self):
        return self.isGridOn_field
    

    def isGridPossible(self):
        return self.isGridPossible_field
    

    def getGrid(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.grid
    

    def getZoom(self):
        return self.zoom
    

    @java_hints(value="bool")
    def showGrid(self, value):
        self.isGridOn_field = value
    

    @java_hints(zoom="int")
    def setZoom(self, zoom):
        self.zoom = zoom
        if self.zoom < 1:
            zoom = 1
        self.isChanged = True
# from org.allbinary.graphics.GPoint import GPoint


