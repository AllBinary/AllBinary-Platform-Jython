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
# package bundle.input.automation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.osgi.framework.BundleActivator import BundleActivator
from ab.bundle.input.automation.InputAutomationBundleActivatorListenerInterface import InputAutomationBundleActivatorListenerInterface


class InputAutomationBundleActivator(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BundleActivator, InputAutomationBundleActivatorListenerInterface))
    moduleManagementThread = None
    bundleContext = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        InputAutomationBundleActivator._init_fields(self)
    

    @staticmethod
    def getBundleContext():
        from ab.org.osgi.framework.BundleContext import BundleContext
        return InputAutomationBundleActivator.bundleContext
    

    # throws Exception
    @java_hints(bundleContext="BundleContext")
    def start(self, bundleContext):
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.org.allbinary.input.automation.InputAutomationJFrame import InputAutomationJFrame
        from ab.org.allbinary.input.automation.module.osgi.InputAutomationNewBundleRunnable import InputAutomationNewBundleRunnable
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.START)
            InputAutomationBundleActivator.bundleContext = bundleContext
            InputAutomationBundleActivator.moduleManagementThread = JavaThread(target=InputAutomationNewBundleRunnable(self).run)
            InputAutomationBundleActivator.moduleManagementThread.start()
            InputAutomationJFrame.create(self)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.START, e)
            raise e
    

    # throws Exception
    def registerAsService(self):
        from ab.bundle.input.automation.module.configuration.InputAutomationConfigurationModuleChangeListener import InputAutomationConfigurationModuleChangeListener
        from ab.bundle.input.automation.robot.InputAutomationRobotChangeListener import InputAutomationRobotChangeListener
        from ab.org.allbinary.input.automation.osgi.InputAutomationServiceFactory import InputAutomationServiceFactory
        from ab.org.allbinary.osgi.OSGIActivatorUtil import OSGIActivatorUtil
        OSGIActivatorUtil.registerAsService(self.getBundleContext(), InputAutomationServiceFactory.getInstance(), __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(InputAutomationConfigurationModuleChangeListener))
        OSGIActivatorUtil.registerAsService(self.getBundleContext(), InputAutomationServiceFactory.getInstance(), __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(InputAutomationRobotChangeListener))
    

    # throws Exception
    def useServices(self):
        from ab.org.allbinary.input.automation.module.osgi.InputAutomationModuleServiceConsumer import InputAutomationModuleServiceConsumer
        from ab.org.allbinary.input.automation.robot.osgi.InputAutomationRobotServiceConsumer import InputAutomationRobotServiceConsumer
        InputAutomationRobotServiceConsumer(self.getBundleContext()).process()
        InputAutomationModuleServiceConsumer(self.getBundleContext()).process()
    

    # throws Exception
    @java_hints(context="BundleContext")
    def stop(self, context):
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.org.allbinary.input.automation.InputAutomationJFrame import InputAutomationJFrame
        self.logUtil.putF(self.commonStrings.START, self, "stop")
        if InputAutomationJFrame.getInstance() is not None:
            InputAutomationJFrame.destroy()
        else:
            self.logUtil.putF("Nothing to stop", self, "stop")
# from org.osgi.framework.BundleContext import BundleContext
# from bundle.input.automation.module.configuration.InputAutomationConfigurationModuleChangeListener import InputAutomationConfigurationModuleChangeListener
# from bundle.input.automation.robot.InputAutomationRobotChangeListener import InputAutomationRobotChangeListener
# from org.allbinary.input.automation.InputAutomationJFrame import InputAutomationJFrame
# from org.allbinary.input.automation.module.osgi.InputAutomationModuleServiceConsumer import InputAutomationModuleServiceConsumer
# from org.allbinary.input.automation.module.osgi.InputAutomationNewBundleRunnable import InputAutomationNewBundleRunnable
# from org.allbinary.input.automation.osgi.InputAutomationServiceFactory import InputAutomationServiceFactory
# from org.allbinary.input.automation.robot.osgi.InputAutomationRobotServiceConsumer import InputAutomationRobotServiceConsumer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.osgi.OSGIActivatorUtil import OSGIActivatorUtil
# from org.allbinary.string.CommonStrings import CommonStrings


