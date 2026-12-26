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
# package org.allbinary.input.media.image.capture

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ScreenScavangerRobot(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self):
        ScreenScavangerRobot._init_fields(self)
    

    # throws Exception
    def getScreenAsBufferedImages(self):
        from ab.org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        self.logUtil.putF(self.commonStrings.START, self, "getScreenAsBufferedImages")
        dimScreenSize = Toolkit.getDefaultToolkit().getScreenSize()
        rectScreenSize = Rectangle(dimScreenSize)
        robotHashtable = InputRobotFactory.getInstance().get()
        bufferedImageArray = [None] * (1)
        index = 0
        inputRobotInterface = robotHashtable.get("Java Robot")
        bufferedImageArray[index] = inputRobotInterface.createScreenCapture(rectScreenSize)
        self.logUtil.putF("Finish", self, "getScreenAsBufferedImages")
        return bufferedImageArray
# from java.awt.Dimension import Dimension
# from java.awt.Rectangle import Rectangle
# from java.awt.Toolkit import Toolkit
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.input.automation.robot.InputRobotFactory import InputRobotFactory
# from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable


