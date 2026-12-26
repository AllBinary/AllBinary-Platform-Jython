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
# package org.allbinary.android.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class AnalogControllerHelper(object):

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        if "reduceTimeFactor" not in vars(self): self.reduceTimeFactor = 0
        self.SCALE_VALUE = AnalogControllerConfigurationFactory.getInstance().SCALE_VALUE
        self.rightTimeElapsedHelper = TimeDelayHelper(0)
        self.leftTimeElapsedHelper = TimeDelayHelper(0)
        self.downTimeElapsedHelper = TimeDelayHelper(0)
        self.upTimeElapsedHelper = TimeDelayHelper(0)
    

    @java_hints(reduceTimeFactor="int")
    def __init__(self, reduceTimeFactor):
        AnalogControllerHelper._init_fields(self)
        self.reduceTimeFactor = reduceTimeFactor
    

    # throws Exception
    @java_hints(collidableDestroyableDamageableLayer="CollidableDestroyableDamageableLayer", xAnalogValue="int")
    def right(self, collidableDestroyableDamageableLayer, xAnalogValue):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.rightTimeElapsedHelper.delay = (int(((_jw if [_jw for _jw in (self.SCALE_VALUE - xAnalogValue,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(self.reduceTimeFactor) & 31))
        if java_predicate(self.rightTimeElapsedHelper, "isTimeTNT"):
            collidableDestroyableDamageableLayer.right()
    

    # throws Exception
    @java_hints(collidableDestroyableDamageableLayer="CollidableDestroyableDamageableLayer", xAnalogValue="int")
    def left(self, collidableDestroyableDamageableLayer, xAnalogValue):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.leftTimeElapsedHelper.delay = (int(((_jw if [_jw for _jw in (self.SCALE_VALUE + xAnalogValue,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(self.reduceTimeFactor) & 31))
        if java_predicate(self.leftTimeElapsedHelper, "isTimeTNT"):
            collidableDestroyableDamageableLayer.left()
    

    # throws Exception
    @java_hints(collidableDestroyableDamageableLayer="CollidableDestroyableDamageableLayer", xAnalogValue="int")
    def up(self, collidableDestroyableDamageableLayer, xAnalogValue):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.upTimeElapsedHelper.delay = (int(((_jw if [_jw for _jw in (self.SCALE_VALUE - xAnalogValue,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(self.reduceTimeFactor) & 31))
        if java_predicate(self.upTimeElapsedHelper, "isTimeTNT"):
            collidableDestroyableDamageableLayer.up()
    

    # throws Exception
    @java_hints(collidableDestroyableDamageableLayer="CollidableDestroyableDamageableLayer", xAnalogValue="int")
    def down(self, collidableDestroyableDamageableLayer, xAnalogValue):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.downTimeElapsedHelper.delay = (int(((_jw if [_jw for _jw in (self.SCALE_VALUE + xAnalogValue,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(self.reduceTimeFactor) & 31))
        if java_predicate(self.downTimeElapsedHelper, "isTimeTNT"):
            collidableDestroyableDamageableLayer.down()
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
from ab.org.allbinary.android.input.motion.AnalogControllerConfigurationFactory import AnalogControllerConfigurationFactory


