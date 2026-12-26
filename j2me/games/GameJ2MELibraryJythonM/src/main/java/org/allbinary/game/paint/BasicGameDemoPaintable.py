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
# package org.allbinary.game.paint

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.StatePaintable import StatePaintable


@java_inherited_overloads
class BasicGameDemoPaintable(StatePaintable):
    def _java_defaults(self):
        vars(self).setdefault("mainDemoStatePaintable", None)
        vars(self).setdefault("ownershipPaintable", None)
        vars(self).setdefault("helpPaintableInterface", None)
        vars(self).setdefault("currentStatePaintable", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        if "mainDemoStatePaintable" not in vars(self): self.mainDemoStatePaintable = None
        if "ownershipPaintable" not in vars(self): self.ownershipPaintable = None
        if "helpPaintableInterface" not in vars(self): self.helpPaintableInterface = None
        self.currentStatePaintable = NullPaintable.getInstance()
    

    @java_hints(mainDemoStatePaintable="Paintable", ownershipPaintable="Paintable", helpPaintableInterface="Paintable")
    def __init__(self, mainDemoStatePaintable, ownershipPaintable, helpPaintableInterface):
        BasicGameDemoPaintable._java_defaults(self)
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        super(BasicGameDemoPaintable, self).__init__()
        BasicGameDemoPaintable._init_fields(self)
        self.mainDemoStatePaintable = mainDemoStatePaintable
        self.setCurrentStatePaintable(NullPaintable.getInstance())
        self.ownershipPaintable = ownershipPaintable
        self.helpPaintableInterface = helpPaintableInterface
    

    @java_hints(state="int")
    def setState(self, state):
        if state == 0:
            self.setCurrentStatePaintable(self.getMainDemoStatePaintable())
        elif state == 1:
            self.setCurrentStatePaintable(self.helpPaintableInterface)
        else:
            self.setCurrentStatePaintable(self.ownershipPaintable)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.getCurrentStatePaintable().paint(graphics)
    

    def getHelpPaintableInterface(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.helpPaintableInterface
    

    @java_hints(currentStatePaintable="Paintable")
    def setCurrentStatePaintable(self, currentStatePaintable):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        self.currentStatePaintable = currentStatePaintable
    

    def getCurrentStatePaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.currentStatePaintable
    

    def getMainDemoStatePaintable(self):
        from ab.org.allbinary.graphics.paint.Paintable import Paintable
        return self.mainDemoStatePaintable
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.Paintable import Paintable


