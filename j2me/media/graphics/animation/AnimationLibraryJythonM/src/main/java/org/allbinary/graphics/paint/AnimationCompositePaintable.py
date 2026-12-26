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
# package org.allbinary.graphics.paint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.InitUpdatePaintable import InitUpdatePaintable


@java_inherited_overloads
class AnimationCompositePaintable(InitUpdatePaintable):
    def _java_defaults(self):
        vars(self).setdefault("animationInterface", None)

    def _init_fields(self):
        if "animationInterface" not in vars(self): self.animationInterface = None
    

    @java_hints(animationInterface="Animation")
    def __init__(self, animationInterface):
        AnimationCompositePaintable._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        super(AnimationCompositePaintable, self).__init__()
        AnimationCompositePaintable._init_fields(self)
        self.animationInterface = animationInterface
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintXY(graphics, 0, 0)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintThreedXYZ(graphics, 0, 0, 0)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation


