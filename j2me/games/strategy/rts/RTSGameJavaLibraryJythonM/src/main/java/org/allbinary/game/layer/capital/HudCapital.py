# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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
# package org.allbinary.game.layer.capital

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.capital.Capital import Capital


@java_inherited_overloads
class HudCapital(Capital):
    def _java_defaults(self):
        vars(self).setdefault("capitalGraphic", None)

    def _init_fields(self):
        if "capitalGraphic" not in vars(self): self.capitalGraphic = None
    

    @java_hints(moneyGraphic="NumberStringHud")
    def __init__(self, moneyGraphic):
        HudCapital._java_defaults(self)
        from ab.org.allbinary.game.ag.layer.hud.basic.NumberStringHud import NumberStringHud
        super(HudCapital, self).__init__()
        HudCapital._init_fields(self)
        self.capitalGraphic = moneyGraphic
    

    @java_hints(points="int")
    def removeMoney(self, points):
        java_super_call(super(HudCapital, self), "removeMoney", points)
        self.capitalGraphic.reduce(points)
    

    def getTotalMoney(self):
        return self.capitalGraphic.get()
    

    @java_hints(points="int")
    def addMoney(self, points):
        java_super_call(super(HudCapital, self), "addMoney", points)
        self.capitalGraphic.add(points)
# from org.allbinary.game.ag.layer.hud.basic.NumberStringHud import NumberStringHud


