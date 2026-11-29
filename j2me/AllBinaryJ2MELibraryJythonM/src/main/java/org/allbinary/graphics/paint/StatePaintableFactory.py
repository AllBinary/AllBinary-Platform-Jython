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
# package org.allbinary.graphics.paint

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class StatePaintableFactory(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return StatePaintableFactory.instance


def _StatePaintableFactory_instance():
    from ab.org.allbinary.graphics.paint.StatePaintable import StatePaintable
    return StatePaintable()

lazy_static(StatePaintableFactory, "instance", _StatePaintableFactory_instance)

