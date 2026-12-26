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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.osgi.service.InputAutomationServiceConsumer import InputAutomationServiceConsumer


@java_inherited_overloads
class InputAutomationRobotServiceConsumer(InputAutomationServiceConsumer):
    

    @java_hints(bundleContext="BundleContext")
    def __init__(self, bundleContext):
        from ab.org.allbinary.input.automation.robot.osgi.InputAutomationRobotOSGIServiceVisitor import InputAutomationRobotOSGIServiceVisitor
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.bundle.input.automation.robot.InputAutomationRobotServiceInterface import InputAutomationRobotServiceInterface
        super(InputAutomationRobotServiceConsumer, self).__init__(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(InputAutomationRobotServiceInterface), bundleContext, InputAutomationRobotOSGIServiceVisitor())
# from org.osgi.framework.BundleContext import BundleContext
# from bundle.input.automation.robot.InputAutomationRobotServiceInterface import InputAutomationRobotServiceInterface


