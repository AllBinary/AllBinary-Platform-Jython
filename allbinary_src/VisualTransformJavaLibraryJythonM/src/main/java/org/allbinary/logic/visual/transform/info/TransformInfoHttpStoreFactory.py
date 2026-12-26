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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.logic.visual.transform.info.TransformInfoFactoryInterface import TransformInfoFactoryInterface


class TransformInfoHttpStoreFactory(TransformInfoFactoryInterface):
    instance = None
    

    @staticmethod
    def getInstance_j0():
        return TransformInfoHttpStoreFactory.instance
    

    def __init__(self):
        pass
    

    # throws Exception
    @java_hints(databaseHashMap="HashMap", propertiesHashMap="HashMap", pageContext="PageContext")
    def getInstance_j3(self, databaseHashMap, propertiesHashMap, pageContext):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpStore import TransformInfoHttpStore
        from ab.java.util.HashMap import HashMap
        return TransformInfoHttpStore(databaseHashMap, propertiesHashMap, pageContext)

    def getInstance(self=None, *args):
        if self is None and not args: return TransformInfoHttpStoreFactory.getInstance_j0()
        implementation = TransformInfoHttpStoreFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, TransformInfoHttpStoreFactory)(*args)
        return super(TransformInfoHttpStoreFactory, self).getInstance(*args)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext


def _TransformInfoHttpStoreFactory_instance():
    return TransformInfoHttpStoreFactory()

lazy_static(TransformInfoHttpStoreFactory, "instance", _TransformInfoHttpStoreFactory_instance)

