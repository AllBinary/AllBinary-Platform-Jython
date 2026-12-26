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
# package org.allbinary.vector

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class VectorInfo(object):

    def _init_fields(self):
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
        if "points" not in vars(self): self.points = None
        if "totalFrames" not in vars(self): self.totalFrames = 0
    

    @java_hints(width="int", height="int", points="list[list[int]]", totalFrames="int")
    def __init__(self, width, height, points, totalFrames):
        VectorInfo._init_fields(self)
        self.width = width
        self.height = height
        self.points = points
        self.totalFrames = totalFrames
    

    def getWidth(self):
        return self.width
    

    @java_hints(width="int")
    def setWidth(self, width):
        self.width = width
    

    def getHeight(self):
        return self.height
    

    @java_hints(height="int")
    def setHeight(self, height):
        self.height = height
    

    def getPoints(self):
        return self.points
    

    @java_hints(points="list[list[int]]")
    def setPoints(self, points):
        self.points = points
    

    def getTotalFrames(self):
        return self.totalFrames
    

    @java_hints(totalFrames="int")
    def setTotalFrames(self, totalFrames):
        self.totalFrames = totalFrames


