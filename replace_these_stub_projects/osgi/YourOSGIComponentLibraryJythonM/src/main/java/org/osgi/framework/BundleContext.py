# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.osgi.framework

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class BundleContext(object):
    

    def getBundles(self):
        raise NotImplementedError()
    

    # throws BundleException
    def installBundle(self, location):
        raise NotImplementedError()
    

    def registerService(self, clazz, service, properties):
        raise NotImplementedError()
    

    def getService(self, reference):
        raise NotImplementedError()
    

    # throws InvalidSyntaxException
    def getServiceReferences(self, clazz, filter):
        raise NotImplementedError()
    

    def getServiceReference(self, clazz):
        raise NotImplementedError()
# from java.util.Dictionary import Dictionary


