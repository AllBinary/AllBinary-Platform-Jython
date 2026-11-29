# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.image.opengles

from __future__ import absolute_import, division, print_function, unicode_literals



class OpenGLESImageProperties(object):

    def _init_fields(self):
        self.textureID = -1
        self.scaleX = 1.0
        self.scaleY = 1.0
        self.scaleX2 = 1.0
        self.scaleY2 = 1.0
        if "angle" not in vars(self): self.angle = 0
        self.redf = 1.0
        self.greenf = 1.0
        self.bluef = 1.0
        if "alphaf" not in vars(self): self.alphaf = 0.0

    def __init__(self):
        OpenGLESImageProperties._init_fields(self)


