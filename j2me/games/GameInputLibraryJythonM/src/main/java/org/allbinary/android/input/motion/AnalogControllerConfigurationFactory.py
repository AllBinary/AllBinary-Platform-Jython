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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AnalogControllerConfigurationFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.android.input.motion.event.AnalogControllerConfigurationEvent import AnalogControllerConfigurationEvent
        from ab.org.allbinary.logic.math.ScaleFactorFactory import ScaleFactorFactory
        self.SCALE_FACTOR = ScaleFactorFactory.getInstance().DEFAULT_SCALE_FACTOR
        self.SCALE_VALUE = ScaleFactorFactory.getInstance().DEFAULT_SCALE_VALUE
        if "available" not in vars(self): self.available = False
        self.analogControllerConfigurationEvent = AnalogControllerConfigurationEvent(self)
    

    @staticmethod
    def getInstance():
        return AnalogControllerConfigurationFactory.instance
    

    def __init__(self):
        AnalogControllerConfigurationFactory._init_fields(self)
    

    def isAvailable(self):
        return self.available
    

    # throws Exception
    def setAvailable(self, available):
        from ab.org.allbinary.android.input.motion.event.AnalogControllerConfigurationEventHandler import AnalogControllerConfigurationEventHandler
        self.available = available
        AnalogControllerConfigurationEventHandler.getInstance().fireEvent(self.analogControllerConfigurationEvent)
# from org.allbinary.android.input.motion.event.AnalogControllerConfigurationEvent import AnalogControllerConfigurationEvent
# from org.allbinary.android.input.motion.event.AnalogControllerConfigurationEventHandler import AnalogControllerConfigurationEventHandler
# from org.allbinary.logic.math.ScaleFactorFactory import ScaleFactorFactory


def _AnalogControllerConfigurationFactory_instance():
    return AnalogControllerConfigurationFactory()

lazy_static(AnalogControllerConfigurationFactory, "instance", _AnalogControllerConfigurationFactory_instance)

