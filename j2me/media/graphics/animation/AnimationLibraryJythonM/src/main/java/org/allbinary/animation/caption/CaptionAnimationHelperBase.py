# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.animation.caption

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.animation.Animation import Animation


@java_inherited_overloads
class CaptionAnimationHelperBase(Animation):
    INSTANCE = None

    def __init__(self):
        super(CaptionAnimationHelperBase, self).__init__()
    

    def isShowing(self):
        return False
    

    def tick(self):
        pass
    

    def update(self, message, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor


def _CaptionAnimationHelperBase_INSTANCE():
    return CaptionAnimationHelperBase()

lazy_static(CaptionAnimationHelperBase, "INSTANCE", _CaptionAnimationHelperBase_INSTANCE)

