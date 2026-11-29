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
# package org.allbinary.input.automation

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class RemoteFramework(object):
    

    def connect(self, host):
        from ab.org.osgi.framework.BundleContext import BundleContext
        raise NotImplementedError()
    

    def disconnect(self, bc):
        from ab.org.osgi.framework.BundleContext import BundleContext
        raise NotImplementedError()
    

    def getSystemProperties(self, bc):
        from ab.java.util.Map import Map
        from ab.org.osgi.framework.BundleContext import BundleContext
        raise NotImplementedError()
# from java.util.Map import Map
# from org.osgi.framework.BundleContext import BundleContext


