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

from ab.java.lang.JavaRuntimeStatic import java_predicate


class AnalogControllerHelper(object):

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        if "reduceTimeFactor" not in vars(self): self.reduceTimeFactor = 0
        self.SCALE_VALUE = AnalogControllerConfigurationFactory.getInstance().SCALE_VALUE
        self.rightTimeElapsedHelper = TimeDelayHelper(0)
        self.leftTimeElapsedHelper = TimeDelayHelper(0)
        self.downTimeElapsedHelper = TimeDelayHelper(0)
        self.upTimeElapsedHelper = TimeDelayHelper(0)
    

    def __init__(self, reduceTimeFactor):
        AnalogControllerHelper._init_fields(self)
        self.reduceTimeFactor = reduceTimeFactor
    

    # throws Exception
    def right(self, collidableDestroyableDamageableLayer, xAnalogValue):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.rightTimeElapsedHelper.delay = (int((self.SCALE_VALUE - xAnalogValue)) >> (int(self.reduceTimeFactor) & 31))
        if java_predicate(self.rightTimeElapsedHelper, "isTimeTNT"):
            collidableDestroyableDamageableLayer.right()
    

    # throws Exception
    def left(self, collidableDestroyableDamageableLayer, xAnalogValue):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.leftTimeElapsedHelper.delay = (int((self.SCALE_VALUE + xAnalogValue)) >> (int(self.reduceTimeFactor) & 31))
        if java_predicate(self.leftTimeElapsedHelper, "isTimeTNT"):
            collidableDestroyableDamageableLayer.left()
    

    # throws Exception
    def up(self, collidableDestroyableDamageableLayer, xAnalogValue):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.upTimeElapsedHelper.delay = (int((self.SCALE_VALUE - xAnalogValue)) >> (int(self.reduceTimeFactor) & 31))
        if java_predicate(self.upTimeElapsedHelper, "isTimeTNT"):
            collidableDestroyableDamageableLayer.up()
    

    # throws Exception
    def down(self, collidableDestroyableDamageableLayer, xAnalogValue):
        from ab.org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
        self.downTimeElapsedHelper.delay = (int((self.SCALE_VALUE + xAnalogValue)) >> (int(self.reduceTimeFactor) & 31))
        if java_predicate(self.downTimeElapsedHelper, "isTimeTNT"):
            collidableDestroyableDamageableLayer.down()
# from org.allbinary.game.layer.special.CollidableDestroyableDamageableLayer import CollidableDestroyableDamageableLayer
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
from ab.org.allbinary.android.input.motion.AnalogControllerConfigurationFactory import AnalogControllerConfigurationFactory


