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
# package org.allbinary.game.layer.hud.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class GameNotificationEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("string", None)
        vars(self).setdefault("seconds", None)
        vars(self).setdefault("basicColor", None)
        vars(self).setdefault("removeable", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.string = StringUtil.getInstance().EMPTY_STRING
        if "seconds" not in vars(self): self.seconds = None
        self.basicColor = BasicColorFactory.getInstance().BLACK
        if "removeable" not in vars(self): self.removeable = None
    

    @java_hints(anyType="object", string="str", seconds="int", basicColor="BasicColor", permanent="bool")
    def __init__(self, anyType, string, seconds, basicColor, permanent):
        GameNotificationEvent._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(GameNotificationEvent, self).__init__(anyType)
        GameNotificationEvent._init_fields(self)
        self.setString(string)
        self.seconds = seconds
        self.setBasicColorP(basicColor)
        self.removeable = permanent
    

    def getString(self):
        return self.string
    

    def getSeconds(self):
        return self.seconds
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
    

    def getPermanent(self):
        return self.removeable
    

    @java_hints(string="str")
    def setString(self, string):
        self.string = string
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.string.StringUtil import StringUtil


