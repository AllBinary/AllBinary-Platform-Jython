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
# package org.allbinary.bundle.logic.preloader

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.osgi.framework.BundleActivator import BundleActivator


class AllBinaryPreloaderActivator(BundleActivator):
    context = None
    CRYPT_REGISTRY_NAME = "bundle.abcs.logic.system.loader.CryptService"

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
    

    def __init__(self):
        AllBinaryPreloaderActivator._init_fields(self)
    

    @staticmethod
    def getBundleContext():
        from ab.org.osgi.framework.BundleContext import BundleContext
        return AllBinaryPreloaderActivator.context
    

    # throws Exception
    @java_hints(context="BundleContext")
    def start(self, context):
        from ab.org.osgi.framework.BundleContext import BundleContext
        try:
            self.logUtil.putF(self.commonStrings.START, self, "start")
            AllBinaryPreloaderActivator.context = context
            self.registerAsService()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "start", e)
            raise e
    

    # throws Exception
    def registerAsService(self):
        from ab.org.osgi.framework.ServiceReference import ServiceReference
        from ab.org.osgi.framework.ServiceRegistration import ServiceRegistration
        from ab.org.allbinary.bundle.logic.system.loader.CryptServiceFactory import CryptServiceFactory
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        properties = StdUtil.getInstance().createHashtable()
        serviceRegistration = AllBinaryPreloaderActivator.context.registerService(AllBinaryPreloaderActivator.CRYPT_REGISTRY_NAME, CryptServiceFactory(), properties)
        serviceReference = serviceRegistration.getReference()
        serviceReference = AllBinaryPreloaderActivator.context.getServiceReference(AllBinaryPreloaderActivator.CRYPT_REGISTRY_NAME)
        if serviceReference is None:
            raise Exception("No Such Service Reference")
    

    # throws Exception
    @java_hints(context="BundleContext")
    def stop(self, context):
        from ab.org.osgi.framework.BundleContext import BundleContext
        self.logUtil.putF(self.commonStrings.START, self, "stop")
# from org.osgi.framework.BundleContext import BundleContext
# from org.osgi.framework.ServiceReference import ServiceReference
# from org.osgi.framework.ServiceRegistration import ServiceRegistration
# from org.allbinary.bundle.logic.system.loader.CryptServiceFactory import CryptServiceFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable


