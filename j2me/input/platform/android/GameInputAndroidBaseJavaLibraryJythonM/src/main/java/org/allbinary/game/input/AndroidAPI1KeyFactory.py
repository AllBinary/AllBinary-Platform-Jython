# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.AndroidKeyFactory import AndroidKeyFactory


@java_inherited_overloads
class AndroidAPI1KeyFactory(AndroidKeyFactory):
    instance = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if AndroidAPI1KeyFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            AndroidAPI1KeyFactory.instance = AndroidAPI1KeyFactory()
        return AndroidAPI1KeyFactory.instance
    

    def __init__(self):
        super(AndroidAPI1KeyFactory, self).__init__()
# from org.allbinary.logic.NullUtil import NullUtil


def _AndroidAPI1KeyFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(AndroidAPI1KeyFactory, "instance", _AndroidAPI1KeyFactory_instance)

