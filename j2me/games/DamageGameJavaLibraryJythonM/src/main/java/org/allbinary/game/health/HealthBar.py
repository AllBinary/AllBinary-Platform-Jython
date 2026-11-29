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
# package org.allbinary.game.health

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.paint.Paintable import Paintable
from ab.org.allbinary.game.health.HealthListenerInterface import HealthListenerInterface


@java_inherited_overloads
class HealthBar(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Paintable, HealthListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("animationInterface", None)
        vars(self).setdefault("healthInterface", None)
        vars(self).setdefault("allbinaryLayer", None)

    def _init_fields(self):
        if "animationInterface" not in vars(self): self.animationInterface = None
        if "healthInterface" not in vars(self): self.healthInterface = None
        if "allbinaryLayer" not in vars(self): self.allbinaryLayer = None
    

    def __init__(self, layerInterface, healthInterface, animationInterface, direction):
        HealthBar._java_defaults(self)
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(HealthBar, self).__init__()
        HealthBar._init_fields(self)
        self.allbinaryLayer = layerInterface
        self.animationInterface = animationInterface
        self.healthInterface = healthInterface
        self.healthInterface.addListener(self)
        self.onHealthChange()
    

    def onHealthChange(self):
        self.animationInterface.onHealthChange(java_divide(self.healthInterface.getHealth() * self.allbinaryLayer.getWidth(), self.healthInterface.getMaxHealth()))
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintXY(graphics, 0, 0)
    

    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintThreedXYZ(graphics, 0, 0, 0)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


