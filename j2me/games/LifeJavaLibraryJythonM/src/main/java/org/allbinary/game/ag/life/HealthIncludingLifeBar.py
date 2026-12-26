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
# package org.allbinary.game.ag.life

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.health.HealthListenerInterface import HealthListenerInterface
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class HealthIncludingLifeBar(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Paintable, HealthListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("animationInterface", None)
        vars(self).setdefault("life", None)
        vars(self).setdefault("healthInterface", None)
        vars(self).setdefault("allbinaryLayer", None)

    def _init_fields(self):
        if "animationInterface" not in vars(self): self.animationInterface = None
        if "life" not in vars(self): self.life = None
        if "healthInterface" not in vars(self): self.healthInterface = None
        if "allbinaryLayer" not in vars(self): self.allbinaryLayer = None
    

    # throws Exception
    @staticmethod
    @java_hints(layerInterface="AllBinaryLayer", life="Life", healthInterface="Health", location="int", direction="int")
    def createHealthIncludingLifeBar(layerInterface, life, healthInterface, location, direction):
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.health.HealthBarTwodAnimation import HealthBarTwodAnimation
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        return HealthIncludingLifeBar(layerInterface, life, healthInterface, HealthBarTwodAnimation(layerInterface, location), direction)
    

    @java_hints(layerInterface="AllBinaryLayer", life="Life", healthInterface="Health", animationInterface="HealthBarAnimation", direction="int")
    def __init__(self, layerInterface, life, healthInterface, animationInterface, direction):
        HealthIncludingLifeBar._java_defaults(self)
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.game.health.HealthBarAnimation import HealthBarAnimation
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(HealthIncludingLifeBar, self).__init__()
        HealthIncludingLifeBar._init_fields(self)
        self.allbinaryLayer = layerInterface
        self.animationInterface = animationInterface
        self.life = life
        self.healthInterface = healthInterface
        self.healthInterface.addListener(self)
        self.onHealthChange()
    

    def onHealthChange(self):
        self.animationInterface.onHealthChange(java_divide(((self.healthInterface.getHealth() + (self.healthInterface.getMaxHealth() * self.life.get())) * self.allbinaryLayer.getWidth()), (self.healthInterface.getMaxHealth() + (self.healthInterface.getMaxHealth() * self.life.getStartLives()))))
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintXY(graphics, 0, 0)
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animationInterface.paintThreedXYZ(graphics, 0, 0, 0)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.health.Health import Health
# from org.allbinary.game.health.HealthBarAnimation import HealthBarAnimation
# from org.allbinary.game.health.HealthBarTwodAnimation import HealthBarTwodAnimation
# from org.allbinary.game.health.HealthInterface import HealthInterface
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


