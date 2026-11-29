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



class IntegerDimension(object):

    def _init_fields(self):
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
    

    def __init__(self, width, height):
        IntegerDimension._init_fields(self)
        self.setWidth(width)
        self.setHeight(height)
    

    def getWidth(self):
        return self.width
    

    def setWidth(self, width):
        self.width = width
    

    def getHeight(self):
        return self.height
    

    def setHeight(self, height):
        self.height = height


