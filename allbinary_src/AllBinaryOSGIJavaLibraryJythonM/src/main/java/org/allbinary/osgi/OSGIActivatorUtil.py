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
# package org.allbinary.osgi

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class OSGIActivatorUtil(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    @java_hints(bundleContext="BundleContext", anyType="object", serviceName="str")
    def registerAsService_j3(bundleContext, anyType, serviceName):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.osgi.framework.BundleContext import BundleContext
        OSGIActivatorUtil.registerAsService(bundleContext, anyType, serviceName, StdUtil.getInstance().createHashtable())
    

    # throws Exception
    @staticmethod
    @java_hints(bundleContext="BundleContext", anyType="object", serviceName="str", properties="ABHashtable[object, object]")
    def registerAsService_j4(bundleContext, anyType, serviceName, properties):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.osgi.framework.BundleContext import BundleContext
        from ab.org.osgi.framework.NullServiceReferenceFactory import NullServiceReferenceFactory
        from ab.org.osgi.framework.ServiceReference import ServiceReference
        from ab.org.osgi.framework.ServiceRegistration import ServiceRegistration
        serviceRegistration = bundleContext.registerService(serviceName, anyType, properties)
        serviceReference = serviceRegistration.getReference()
        serviceReference = bundleContext.getServiceReference(serviceName)
        if serviceReference is NullServiceReferenceFactory.getInstance().NULL_SERVICE_REFERENCE:
            raise Exception("No Such Service Reference")

    @staticmethod
    def registerAsService(*args):
        return getattr(OSGIActivatorUtil, "registerAsService_j" + unicode(len(args)))(*args)
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.osgi.framework.BundleContext import BundleContext
# from org.osgi.framework.NullServiceReferenceFactory import NullServiceReferenceFactory
# from org.osgi.framework.ServiceReference import ServiceReference
# from org.osgi.framework.ServiceRegistration import ServiceRegistration


