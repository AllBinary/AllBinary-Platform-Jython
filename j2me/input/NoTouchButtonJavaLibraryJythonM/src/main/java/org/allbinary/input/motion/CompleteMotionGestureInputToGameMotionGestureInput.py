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
# package org.allbinary.input.motion

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CompleteMotionGestureInputToGameMotionGestureInput(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        CompleteMotionGestureInputToGameMotionGestureInput._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CompleteMotionGestureInputToGameMotionGestureInput.instance
    

    def init(self):
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        PreLogUtil.put("No Touch Button = No Compound Motion Gestures", self, self.commonStrings.INIT)
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _CompleteMotionGestureInputToGameMotionGestureInput_instance():
    return CompleteMotionGestureInputToGameMotionGestureInput()

lazy_static(CompleteMotionGestureInputToGameMotionGestureInput, "instance", _CompleteMotionGestureInputToGameMotionGestureInput_instance)

