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
# package org.allbinary.input.automation.module

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.org.allbinary.input.automation.module.AbstractInputAutomationWorker import AbstractInputAutomationWorker


@java_inherited_overloads
class TestInputAutomationActionWorker(AbstractInputAutomationWorker):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("sleep", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "sleep" not in vars(self): self.sleep = 0
    

    @java_hints(sleep="int", inputAutomationActionInterface="InputAutomationActionInterface", imageComparatorConstraintsInterface="ImageComparatorConstraintsInterface", motionRectangleConstraintsInterface="MotionRectangleConstraintsInterface")
    def __init__(self, sleep, inputAutomationActionInterface, imageComparatorConstraintsInterface, motionRectangleConstraintsInterface):
        TestInputAutomationActionWorker._java_defaults(self)
        from ab.org.allbinary.media.image.comparison.ImageComparatorConstraintsInterface import ImageComparatorConstraintsInterface
        from ab.org.allbinary.media.image.comparison.motion.MotionRectangleConstraintsInterface import MotionRectangleConstraintsInterface
        super(TestInputAutomationActionWorker, self).__init__(inputAutomationActionInterface)
        TestInputAutomationActionWorker._init_fields(self)
        self.logUtil.putF("BasicTestAttackWorder", self, self.commonStrings.CONSTRUCTOR)
        self.sleep = sleep
    

    # throws Exception
    def processBetweenWorkers(self):
        time.sleep((2000) / 1000)
    

    # throws Exception
    def process(self):
        from ab.java.util.Set import Set
        from ab.org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.PROCESS)
        hashtable = InputRobotFactory.getInstance().get()
        set = hashtable.keySet()
        inputTypeNameArray = set.toArray()
        size = len(inputTypeNameArray)
        for index in range(0, size):
            inputTypeNameString = inputTypeNameArray[index]
            robot = hashtable.get(inputTypeNameString)
            if self.sleep > 0:
                time.sleep((self.sleep) / 1000)
# from java.util.Set import Set
# from org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
# from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.media.image.comparison.ImageComparatorConstraintsInterface import ImageComparatorConstraintsInterface
# from org.allbinary.media.image.comparison.motion.MotionRectangleConstraintsInterface import MotionRectangleConstraintsInterface
# from org.allbinary.util.ABHashtable import ABHashtable


