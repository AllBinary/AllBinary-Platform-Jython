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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.input.mapping.PersistentInputMapping import PersistentInputMapping


@java_inherited_overloads
class PCGameInputMapping(PersistentInputMapping):
    

    def __init__(self):
        from ab.org.allbinary.game.configuration.persistance.GamePersistanceStrings import GamePersistanceStrings
        super(PCGameInputMapping, self).__init__(GamePersistanceStrings.getInstance().SAVED_INPUT_CONFIGURATION_RECORD_ID)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def init(self, abeClientInformation):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
        from ab.org.allbinary.input.motion.gesture.TrackballMotionGestureFactory import TrackballMotionGestureFactory
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.INIT)
        PCKeyFactory.getInstance()
        TouchMotionGestureFactory.getInstance()
        TrackballMotionGestureFactory.getInstance()
        BasicTouchInputFactory.getInstance()
        java_super_call(super(PCGameInputMapping, self), "init", abeClientInformation)
        if self.getTotalMapped() == 0 or java_predicate(self, "isDefaultNew"):
            self.getInputMapping().addMapping(self.getDefault())
            self.save(abeClientInformation)
    

    @java_hints(input="Input")
    def isDelete(self, input):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        if input is PCKeyFactory.getInstance().DEL:
            return True
        else:
            return False
    

    @java_hints(input="Input")
    def isSystemInput(self, input):
        return False
# from org.allbinary.game.configuration.persistance.GamePersistanceStrings import GamePersistanceStrings
# from org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
# from org.allbinary.input.motion.gesture.TouchMotionGestureFactory import TouchMotionGestureFactory
# from org.allbinary.input.motion.gesture.TrackballMotionGestureFactory import TrackballMotionGestureFactory
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface


