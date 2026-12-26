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
# package org.allbinary.business.category.properties.root.store.theme

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.business.category.properties.root.store.RootStoreCategoryProperties import RootStoreCategoryProperties


@java_inherited_overloads
class RootStoreThemeCategoryProperties(RootStoreCategoryProperties):

    def __init__(self, *args):
        if len(args) == 1:
            RootStoreThemeCategoryProperties._constructor1(self, *args)
        elif len(args) == 2:
            RootStoreThemeCategoryProperties.__jconstructor2(self, *args)

    def __jconstructor2(self, *args):
        if True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbPath" for base in type(args[1]).__mro__)):
            RootStoreThemeCategoryProperties._constructor2_1(self, *args)
        elif True and (args[0] is None or any(base.__name__ == "TransformInfoInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "Node" for base in type(args[1]).__mro__)):
            RootStoreThemeCategoryProperties._constructor2_2(self, *args)
        else:
            RootStoreThemeCategoryProperties._constructor2_3(self, *args)
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def _constructor1(self, transformInfoInterface):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(RootStoreThemeCategoryProperties, self).__init__(transformInfoInterface)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", abPath="AbPath")
    def _constructor2_1(self, transformInfoInterface, abPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(RootStoreThemeCategoryProperties, self).__init__(transformInfoInterface, abPath)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", node="Node")
    def _constructor2_2(self, transformInfoInterface, node):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.w3c.dom.Node import Node
        super(RootStoreThemeCategoryProperties, self).__init__(transformInfoInterface, node)
    

    @java_hints(transformInfoInterface="TransformInfoInterface", categoryPropertiesHashMap="HashMap")
    def _constructor2_3(self, transformInfoInterface, categoryPropertiesHashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(RootStoreThemeCategoryProperties, self).__init__(transformInfoInterface, categoryPropertiesHashMap)
    

    # throws Exception
    def initPath(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
        from ab.org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpStoreInterface import TransformInfoHttpStoreInterface
        transformInfoHttpStoreInterface = self.transformInfoInterface
        storeFrontInterface = StoreFrontFactory.getInstance(transformInfoHttpStoreInterface.getStoreName())
        stringBuffer = StringMaker()
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().XSLPATH)
        stringBuffer.append(storeFrontInterface.getName())
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        stringBuffer.append(FREEBLISKET_PATH_GLOBALS.getInstance().THEMEPATH)
        abPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
        httpServletRequest = transformInfoHttpStoreInterface.getPageContext().getRequest()
        self.webAppAbPath = AbPath(java_str(httpServletRequest.getContextPath()) + (_js if [_js for _js in (unicode(abPath),)][0] is not None else "null"), StringUtil.getInstance().EMPTY_STRING)
        self.setRootFilePath(AbPath((_js if [_js for _js in (URLGLOBALS.getMainPath(),)][0] is not None else "null") + (_js if [_js for _js in (unicode(abPath),)][0] is not None else "null"), StringUtil.getInstance().EMPTY_STRING))
# from java.util.HashMap import HashMap
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.globals.FREEBLISKET_PATH_GLOBALS import FREEBLISKET_PATH_GLOBALS
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpStoreInterface import TransformInfoHttpStoreInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Node import Node


