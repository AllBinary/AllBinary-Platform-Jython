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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.graphics.paint.LocationPaintableInterface import LocationPaintableInterface


# Java interface
@java_inherited_overloads
class AnimationInterface(LocationPaintableInterface):
    

    # throws Exception
    def nextFrame(self):
        raise NotImplementedError()
    

    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        raise NotImplementedError()
# from javax.microedition.lcdui.Graphics import Graphics


