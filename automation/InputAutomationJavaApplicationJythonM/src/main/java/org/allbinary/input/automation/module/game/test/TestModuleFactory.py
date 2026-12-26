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
# package org.allbinary.input.automation.module.game.test

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.automation.module.AbstractInputAutomationFactory import AbstractInputAutomationFactory


@java_inherited_overloads
class TestModuleFactory(AbstractInputAutomationFactory):
    NAME = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("lockObject", None)
        vars(self).setdefault("blankModuleConfigurationJPanel", None)

    def _init_fields(self):
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
        if "blankModuleConfigurationJPanel" not in vars(self): self.blankModuleConfigurationJPanel = None
    

    def __init__(self):
        TestModuleFactory._java_defaults(self)
        from ab.org.allbinary.input.automation.module.configuration.BlankModuleConfigurationJPanel import BlankModuleConfigurationJPanel
        super(TestModuleFactory, self).__init__(TestModuleFactory.NAME, BlankModuleConfigurationJPanel())
        TestModuleFactory._init_fields(self)
    

    def getName(self):
        return TestModuleFactory.NAME
    

    def getConfigurationJPanel(self):
        return self.blankModuleConfigurationJPanel
    

    # throws Exception
    def getInstance(self):
        from ab.org.allbinary.thread.RunnableInterface import RunnableInterface
        with java_monitor(self.lockObject):
            return None
# from javax.swing.JPanel import JPanel
# from org.allbinary.input.automation.module.InputAutomationModuleData import InputAutomationModuleData
# from org.allbinary.input.automation.module.configuration.BlankModuleConfigurationJPanel import BlankModuleConfigurationJPanel
# from org.allbinary.thread.RunnableInterface import RunnableInterface
# from org.allbinary.thread.SynchObject import SynchObject


def _TestModuleFactory_NAME():
    from ab.org.allbinary.input.automation.module.InputAutomationModuleData import InputAutomationModuleData
    return "Test New Game" + (InputAutomationModuleData.MODULE_NAME_END if InputAutomationModuleData.MODULE_NAME_END is not None else "null")

lazy_static(TestModuleFactory, "NAME", _TestModuleFactory_NAME)

