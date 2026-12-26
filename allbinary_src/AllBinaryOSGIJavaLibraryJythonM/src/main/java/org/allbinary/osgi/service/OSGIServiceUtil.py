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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class OSGIServiceUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return OSGIServiceUtil.instance
    

    def __init__(self):
        OSGIServiceUtil._init_fields(self)
    

    # throws Exception
    @java_hints(bundleContext="BundleContext", serviceReferences="list[ServiceReference]")
    def getServicesObjectVector(self, bundleContext, serviceReferences):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.org.osgi.framework.ServiceReference import ServiceReference
        from ab.org.allbinary.osgi.OSGIServiceInterface import OSGIServiceInterface
        vector = BasicArrayListD()
        if serviceReferences is not None:
            size = len(serviceReferences)
            self.logUtil.putF("Service References: " + unicode(size), self, "getServicesObjectVector")
            for index in range(0, size):
                serviceReference = serviceReferences[index]
                if serviceReference is not None:
                    osgiServiceInterface = bundleContext.getService(serviceReference)
                    if osgiServiceInterface is None:
                        raise Exception("No Service For Reference")
                    vector.add(osgiServiceInterface)
        return vector
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.osgi.framework.BundleContext import BundleContext
# from org.osgi.framework.ServiceReference import ServiceReference
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.osgi.OSGIServiceInterface import OSGIServiceInterface


def _OSGIServiceUtil_instance():
    return OSGIServiceUtil()

lazy_static(OSGIServiceUtil, "instance", _OSGIServiceUtil_instance)

