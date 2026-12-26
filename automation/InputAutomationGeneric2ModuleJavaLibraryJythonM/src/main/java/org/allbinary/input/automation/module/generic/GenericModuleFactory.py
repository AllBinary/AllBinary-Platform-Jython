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
# package org.allbinary.input.automation.module.generic

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.input.automation.module.AbstractInputAutomationFactory import AbstractInputAutomationFactory


@java_inherited_overloads
class GenericModuleFactory(AbstractInputAutomationFactory):
    NAME = None
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("lockObject", None)

    def _init_fields(self):
        from ab.org.allbinary.thread.SynchObject import SynchObject
        self.lockObject = SynchObject()
    

    def __init__(self):
        GenericModuleFactory._java_defaults(self)
        from ab.org.allbinary.input.automation.module.generic.configuration.GenericModuleConfigurationJPanel import GenericModuleConfigurationJPanel
        super(GenericModuleFactory, self).__init__(GenericModuleFactory.NAME, GenericModuleConfigurationJPanel())
        GenericModuleFactory._init_fields(self)
    

    # throws Exception
    def getInstance(self):
        from ab.org.allbinary.input.automation.module.generic.GenericInputAutomationAction import GenericInputAutomationAction
        from ab.org.allbinary.input.automation.module.generic.GenericInputAutomationWorker import GenericInputAutomationWorker
        from ab.org.allbinary.input.automation.module.InputAutomationActionInterface import InputAutomationActionInterface
        from ab.org.allbinary.input.automation.module.generic.configuration.GenericModuleConfigurationJPanel import GenericModuleConfigurationJPanel
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
        from ab.org.allbinary.input.automation.module.generic.constraints.NoImageComparatorConstraints import NoImageComparatorConstraints
        from ab.org.allbinary.input.automation.module.generic.constraints.NoMotionRectangleConstraints import NoMotionRectangleConstraints
        from ab.org.allbinary.thread.RunnableInterface import RunnableInterface
        with java_monitor(self.lockObject):
            genericProfile = (self.getConfigurationJPanel()).getSelectedGenericProfile()
            inputAutomationActionInterface = GenericInputAutomationAction()
            return GenericInputAutomationWorker(inputAutomationActionInterface, genericProfile, NoMotionRectangleConstraints(), NoImageComparatorConstraints())
# from org.allbinary.input.automation.module.InputAutomationActionInterface import InputAutomationActionInterface
# from org.allbinary.input.automation.module.InputAutomationModuleData import InputAutomationModuleData
# from org.allbinary.input.automation.module.generic.configuration.GenericModuleConfigurationJPanel import GenericModuleConfigurationJPanel
# from org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
# from org.allbinary.input.automation.module.generic.constraints.NoImageComparatorConstraints import NoImageComparatorConstraints
# from org.allbinary.input.automation.module.generic.constraints.NoMotionRectangleConstraints import NoMotionRectangleConstraints
# from org.allbinary.thread.RunnableInterface import RunnableInterface
# from org.allbinary.thread.SynchObject import SynchObject


def _GenericModuleFactory_NAME():
    from ab.org.allbinary.input.automation.module.InputAutomationModuleData import InputAutomationModuleData
    return "Generic" + (InputAutomationModuleData.MODULE_NAME_END if InputAutomationModuleData.MODULE_NAME_END is not None else "null")

lazy_static(GenericModuleFactory, "NAME", _GenericModuleFactory_NAME)

