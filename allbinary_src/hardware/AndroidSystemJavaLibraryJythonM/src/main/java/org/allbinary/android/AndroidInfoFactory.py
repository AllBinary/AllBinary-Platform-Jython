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
# package org.allbinary.android

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AndroidInfoFactory(object):
    instance = None

    def _init_fields(self):
        from ab.android.os.Build import Build
        self.version = int(Build.VERSION.SDK)

    def __init__(self):
        AndroidInfoFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AndroidInfoFactory.instance
    

    def getVersion(self):
        return self.version
# from android.os.Build import Build


def _AndroidInfoFactory_instance():
    return AndroidInfoFactory()

lazy_static(AndroidInfoFactory, "instance", _AndroidInfoFactory_instance)

