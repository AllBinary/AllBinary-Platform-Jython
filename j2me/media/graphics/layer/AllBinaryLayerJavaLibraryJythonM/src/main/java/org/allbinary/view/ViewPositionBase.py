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
# package org.allbinary.view

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.graphics.GPoint import GPoint


@java_inherited_overloads
class ViewPositionBase(GPoint):
    NULL_VIEW_POSITION = None
    

    def __init__(self, x, y, z):
        super(ViewPositionBase, self).__init__(x, y, z)
    

    def getX2(self):
        return self.getX()
    

    def getY2(self):
        return self.getY()
    

    def getZ2(self):
        return self.getZ()
    

    def setAllbinaryLayer(self, allbinaryLayer):
        pass


def _ViewPositionBase_NULL_VIEW_POSITION():
    return ViewPositionBase(0, 0, 0)

lazy_static(ViewPositionBase, "NULL_VIEW_POSITION", _ViewPositionBase_NULL_VIEW_POSITION)

