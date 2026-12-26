# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.osgi.framework

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class BundleContext(object):
    

    def getBundles(self):
        raise NotImplementedError()
    

    # throws BundleException
    @java_hints(location="str")
    def installBundle(self, location):
        raise NotImplementedError()
    

    @java_hints(clazz="str", service="object", properties="Dictionary")
    def registerService(self, clazz, service, properties):
        raise NotImplementedError()
    

    @java_hints(reference="ServiceReference")
    def getService(self, reference):
        raise NotImplementedError()
    

    # throws InvalidSyntaxException
    @java_hints(clazz="str", filter="str")
    def getServiceReferences(self, clazz, filter):
        raise NotImplementedError()
    

    @java_hints(clazz="str")
    def getServiceReference(self, clazz):
        raise NotImplementedError()
# from java.util.Dictionary import Dictionary


