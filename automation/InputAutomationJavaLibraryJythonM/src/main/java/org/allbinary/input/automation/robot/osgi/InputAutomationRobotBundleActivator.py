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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.osgi.framework.BundleActivator import BundleActivator


class InputAutomationRobotBundleActivator(BundleActivator):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "inputRobotInterface" not in vars(self): self.inputRobotInterface = None
        if "serviceFactory" not in vars(self): self.serviceFactory = None
    

    def __init__(self):
        InputAutomationRobotBundleActivator._init_fields(self)
        self.init()
    

    # throws Exception
    def init(self):
        raise RuntimeError()
    

    # throws Exception
    @java_hints(bundleContext="BundleContext")
    def registerAsService(self, bundleContext):
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.bundle.input.automation.robot.InputAutomationRobotServiceInterface import InputAutomationRobotServiceInterface
        from ab.org.allbinary.osgi.OSGIActivatorUtil import OSGIActivatorUtil
        OSGIActivatorUtil.registerAsService(bundleContext, self.getServiceFactory(), __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(InputAutomationRobotServiceInterface))
    

    # throws Exception
    @java_hints(context="BundleContext")
    def getInputAutomationRobotChangeListener(self, context):
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.org.osgi.framework.ServiceReference import ServiceReference
        from ab.bundle.input.automation.robot.InputAutomationRobotChangeListener import InputAutomationRobotChangeListener
        serviceReference = context.getServiceReference(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(InputAutomationRobotChangeListener))
        if serviceReference is not None:
            inputAutomationRobotChangeListener = context.getService(serviceReference)
            if inputAutomationRobotChangeListener is None:
                raise Exception("No Service For ServiceReference")
            return inputAutomationRobotChangeListener
        else:
            self.logUtil.putF("No ServiceReference: " + (_js if [_js for _js in (__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(InputAutomationRobotChangeListener),)][0] is not None else "null"), self, "getInputAutomationRobotChangeListener")
            return None
    

    @java_hints(context="BundleContext")
    def addRobots(self, context):
        from ab.org.allbinary.input.automation.robot.osgi.InputAutomationRobotUtil import InputAutomationRobotUtil
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.bundle.input.automation.robot.InputAutomationRobotChangeListener import InputAutomationRobotChangeListener
        try:
            self.logUtil.putF(self.commonStrings.START, self, "addRobots")
            inputAutomationRobotChangeListener = self.getInputAutomationRobotChangeListener(context)
            if inputAutomationRobotChangeListener is not None:
                for index in range(0, len(self.getInputRobotInterface())):
                    inputAutomationRobotChangeEvent = InputAutomationRobotUtil.getChangeEvent(self.getInputRobotInterface()[index])
                    inputAutomationRobotChangeListener.onAdd(inputAutomationRobotChangeEvent)
        except Exception as e:
            self.logUtil.putF(self.commonStrings.EXCEPTION, self, "addModules")
    

    @java_hints(context="BundleContext")
    def removeRobots(self, context):
        from ab.org.allbinary.input.automation.robot.osgi.InputAutomationRobotUtil import InputAutomationRobotUtil
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.bundle.input.automation.robot.InputAutomationRobotChangeListener import InputAutomationRobotChangeListener
        try:
            self.logUtil.putF(self.commonStrings.START, self, "removeRobots")
            inputAutomationRobotChangeListener = self.getInputAutomationRobotChangeListener(context)
            if inputAutomationRobotChangeListener is not None:
                for index in range(0, len(self.getInputRobotInterface())):
                    inputAutomationRobotChangeEvent = InputAutomationRobotUtil.getChangeEvent(self.getInputRobotInterface()[index])
                    inputAutomationRobotChangeListener.onRemove(inputAutomationRobotChangeEvent)
        except Exception as e:
            self.logUtil.putF(self.commonStrings.EXCEPTION, self, "removeRobots")
    

    # throws Exception
    @java_hints(context="BundleContext")
    def start(self, context):
        from ab.org.osgi.framework.BundleContext import BundleContext
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.START)
        self.addRobots(context)
        self.registerAsService(context)
    

    # throws Exception
    @java_hints(context="BundleContext")
    def stop(self, context):
        from ab.org.osgi.framework.BundleContext import BundleContext
        self.logUtil.putF("Stop", self, self.commonStrings.START)
        self.removeRobots(context)
    

    def getServiceFactory(self):
        return self.serviceFactory
    

    @java_hints(serviceObject="ServiceFactory")
    def setServiceFactory(self, serviceObject):
        from ab.org.osgi.framework.ServiceFactory import ServiceFactory
        self.serviceFactory = serviceObject
    

    def getInputRobotInterface(self):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        return self.inputRobotInterface
    

    @java_hints(inputRobotInterface="list[InputRobotInterface]")
    def setInputRobotInterface(self, inputRobotInterface):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        self.inputRobotInterface = inputRobotInterface
# from org.osgi.framework.BundleContext import BundleContext
# from org.osgi.framework.ServiceFactory import ServiceFactory
# from org.osgi.framework.ServiceReference import ServiceReference
# from bundle.input.automation.robot.InputAutomationRobotChangeListener import InputAutomationRobotChangeListener
# from bundle.input.automation.robot.InputAutomationRobotServiceInterface import InputAutomationRobotServiceInterface
# from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.osgi.OSGIActivatorUtil import OSGIActivatorUtil
# from org.allbinary.string.CommonStrings import CommonStrings


