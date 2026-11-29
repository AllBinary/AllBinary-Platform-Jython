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
# package org.allbinary.input.automation.robot.osgi

from __future__ import absolute_import, division, print_function, unicode_literals



class InputAutomationRobotInterfaceWrapper(object):

    def _init_fields(self):
        if "inputRobotInterface" not in vars(self): self.inputRobotInterface = None
    

    def __init__(self, inputRobotInterface):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        InputAutomationRobotInterfaceWrapper._init_fields(self)
        self.setInputRobotInterface(inputRobotInterface)
    

    def getInputRobotInterface(self):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        return self.inputRobotInterface
    

    def setInputRobotInterface(self, inputRobotInterface):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        self.inputRobotInterface = inputRobotInterface
# from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface


