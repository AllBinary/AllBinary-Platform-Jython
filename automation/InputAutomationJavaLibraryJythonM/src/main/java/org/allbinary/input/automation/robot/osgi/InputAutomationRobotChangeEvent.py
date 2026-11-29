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



class InputAutomationRobotChangeEvent(object):

    def _init_fields(self):
        if "inputAutomationRobotInterfaceWrapper" not in vars(self): self.inputAutomationRobotInterfaceWrapper = None
    

    def __init__(self, inputAutomationRobotInterfaceWrapper):
        InputAutomationRobotChangeEvent._init_fields(self)
        self.setInputAutomationRobotInterfaceWrapper(inputAutomationRobotInterfaceWrapper)
    

    def getInputAutomationRobotInterfaceWrapper(self):
        return self.inputAutomationRobotInterfaceWrapper
    

    def setInputAutomationRobotInterfaceWrapper(self, inputAutomationRobotInterfaceWrapper):
        self.inputAutomationRobotInterfaceWrapper = inputAutomationRobotInterfaceWrapper


