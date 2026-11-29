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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ScreenCaptureFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ScreenCaptureFactory.instance


def _ScreenCaptureFactory_instance():
    from ab.org.allbinary.graphics.ScreenCaptureNoneFactory import ScreenCaptureNoneFactory
    return ScreenCaptureNoneFactory.getInstance()

lazy_static(ScreenCaptureFactory, "instance", _ScreenCaptureFactory_instance)

