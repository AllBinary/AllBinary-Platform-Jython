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
# package org.allbinary.osgi.service

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class InputAutomationServiceConsumer(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.osgiServiceUtil = OSGIServiceUtil.getInstance()
        if "registryName" not in vars(self): self.registryName = None
        if "bundleContext" not in vars(self): self.bundleContext = None
        if "osgiServiceVisitorInterface" not in vars(self): self.osgiServiceVisitorInterface = None
    

    @java_hints(registryName="str", bundleContext="BundleContext", osgiServiceVisitorInterface="OSGIServiceVisitorInterface")
    def __init__(self, registryName, bundleContext, osgiServiceVisitorInterface):
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.org.allbinary.osgi.OSGIServiceVisitorInterface import OSGIServiceVisitorInterface
        InputAutomationServiceConsumer._init_fields(self)
        self.setRegistryName(registryName)
        self.setBundleContext(bundleContext)
        self.setOsgiServiceVisitorInterface(osgiServiceVisitorInterface)
    

    # throws Exception
    def process(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.osgi.OSGIServiceInterface import OSGIServiceInterface
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.PROCESS)
        vector = self.osgiServiceUtil.getServicesObjectVector(self.getBundleContext(), self.getServiceReferences())
        self.logUtil.putF("Processing " + unicode(vector.size()) + " Services", self, self.commonStrings.PROCESS)
        size = vector.size()
        osgiServiceInterface = None
        for index in range(0, size):
            osgiServiceInterface = vector.get(index)
            if not (self.getOsgiServiceVisitorInterface().visit(osgiServiceInterface)):
                raise Exception("Unable to process service: " + java_str(osgiServiceInterface))
    

    # throws Exception
    def getServiceReferences(self):
        from ab.org.osgi.framework.ServiceReference import ServiceReference
        return self.getBundleContext().getServiceReferences(self.getRegistryName(), None)
    

    def getBundleContext(self):
        from ab.org.osgi.framework.BundleContext import BundleContext
        return self.bundleContext
    

    @java_hints(aBundleContext="BundleContext")
    def setBundleContext(self, aBundleContext):
        from ab.org.osgi.framework.BundleContext import BundleContext
        self.bundleContext = aBundleContext
    

    def getRegistryName(self):
        return self.registryName
    

    @java_hints(registryName="str")
    def setRegistryName(self, registryName):
        self.registryName = registryName
    

    def getOsgiServiceVisitorInterface(self):
        from ab.org.allbinary.osgi.OSGIServiceVisitorInterface import OSGIServiceVisitorInterface
        return self.osgiServiceVisitorInterface
    

    @java_hints(osgiServiceVisitorInterface="OSGIServiceVisitorInterface")
    def setOsgiServiceVisitorInterface(self, osgiServiceVisitorInterface):
        from ab.org.allbinary.osgi.OSGIServiceVisitorInterface import OSGIServiceVisitorInterface
        self.osgiServiceVisitorInterface = osgiServiceVisitorInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.osgi.framework.BundleContext import BundleContext
# from org.osgi.framework.ServiceReference import ServiceReference
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.osgi.OSGIServiceInterface import OSGIServiceInterface
# from org.allbinary.osgi.OSGIServiceVisitorInterface import OSGIServiceVisitorInterface
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.osgi.service.OSGIServiceUtil import OSGIServiceUtil


