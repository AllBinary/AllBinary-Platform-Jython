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
# package org.allbinary.input.automation.module.game

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.input.automation.module.InputAutomationActionInterface import InputAutomationActionInterface


# Java interface
@java_inherited_overloads
class BasicGameInputAutomationActionInterface(InputAutomationActionInterface):
    

    # throws Exception
    def attack(self, rectangle):
        raise NotImplementedError()
    

    # throws Exception
    def target(self, rectangle):
        raise NotImplementedError()
# from java.awt.Rectangle import Rectangle


