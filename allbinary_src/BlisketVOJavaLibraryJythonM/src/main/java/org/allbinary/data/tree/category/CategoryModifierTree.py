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
# package org.allbinary.data.tree.category

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.category.CategoryPrivateTree import CategoryPrivateTree
from ab.org.allbinary.data.tree.category.CategoryModifierTreeInterface import CategoryModifierTreeInterface


@java_inherited_overloads
class CategoryModifierTree(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(CategoryPrivateTree, CategoryModifierTreeInterface))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("directory", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.file.directory.Directory import Directory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.directory = Directory.getInstance()
    

    @java_hints(categoryFactoryInterface="CategoryFactoryInterface")
    def __init__(self, categoryFactoryInterface):
        CategoryModifierTree._java_defaults(self)
        from ab.org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(CategoryModifierTree, self).__init__(categoryFactoryInterface)
        CategoryModifierTree._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
            self.logUtil.putF(self.commonStrings.START, self, "CategoryModifierTree(CategoryFactoryInterface categoryFactoryInterface)")
    

    @java_hints(parentCategoryInterface="CategoryInterface", newChildCategoryInterface="CategoryInterface")
    def insert(self, parentCategoryInterface, newChildCategoryInterface):
        with self._lock:
            return CategoryModifierTree.__dict__["_insert_unlocked"].__get__(self, CategoryModifierTree)(parentCategoryInterface, newChildCategoryInterface)

    @java_hints(parentCategoryInterface="CategoryInterface", newChildCategoryInterface="CategoryInterface")
    def _insert_unlocked(self, parentCategoryInterface, newChildCategoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                self.logUtil.putF("Inserting", self, "insert()")
            if java_predicate(parentCategoryInterface, "isValid"):
                parentCategoryInterface.addChild(newChildCategoryInterface)
                directoryToBeCreatedAbPath = AbPath((_js if [_js for _js in (unicode(newChildCategoryInterface.getRootFilePath()),)][0] is not None else "null") + (_js if [_js for _js in (unicode(newChildCategoryInterface.getPath()),)][0] is not None else "null"), StringUtil.getInstance().EMPTY_STRING)
                (getattr(self.directory, "create_j1_1", self.directory.create) if type(self.directory).__name__ == "Directory" else self.directory.create)(directoryToBeCreatedAbPath)
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().CATEGORY):
                    self.logUtil.putF("Saving", self, "insert()")
                self.save(parentCategoryInterface)
                self.save(newChildCategoryInterface)
            else:
                raise Exception("Will Not Add Null Category")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, "insert", e)
    

    @java_hints(parentCategoryInterface="CategoryInterface", existingChildCategoryInterface="CategoryInterface")
    def delete(self, parentCategoryInterface, existingChildCategoryInterface):
        with self._lock:
            return CategoryModifierTree.__dict__["_delete_unlocked"].__get__(self, CategoryModifierTree)(parentCategoryInterface, existingChildCategoryInterface)

    @java_hints(parentCategoryInterface="CategoryInterface", existingChildCategoryInterface="CategoryInterface")
    def _delete_unlocked(self, parentCategoryInterface, existingChildCategoryInterface):
        from ab.org.allbinary.business.category.CategoryInterface import CategoryInterface
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if java_predicate(parentCategoryInterface, "isValid"):
                parentCategoryInterface.addChild(existingChildCategoryInterface)
                directoryToBeDeletedAbPath = AbPath((_js if [_js for _js in (unicode(existingChildCategoryInterface.getRootFilePath()),)][0] is not None else "null") + (_js if [_js for _js in (unicode(existingChildCategoryInterface.getPath()),)][0] is not None else "null"), StringUtil.getInstance().EMPTY_STRING)
                self.delete(existingChildCategoryInterface)
                parentCategoryInterface.removeChild(existingChildCategoryInterface)
                self.save(parentCategoryInterface)
                (getattr(self.directory, "remove_j1_1", self.directory.remove) if type(self.directory).__name__ == "Directory" else self.directory.remove)(directoryToBeDeletedAbPath)
            else:
                raise Exception("Will Not Add Null Category")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLLOGGING):
                self.logUtil.put(self.commonStrings.FAILURE, self, self.commonStrings.delete, e)
    _declared_delete = delete
    def delete(self, *args, **kwargs):
        if len(args) + len(kwargs) == 2 and (kwargs or (True and (args[0] is None or any(base.__name__ == "CategoryInterface" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "CategoryInterface" for base in type(args[1]).__mro__)))): return CategoryModifierTree._declared_delete(self, *args, **kwargs)
        return super(CategoryModifierTree, self).delete(*args, **kwargs)
# from org.allbinary.business.category.CategoryFactoryInterface import CategoryFactoryInterface
# from org.allbinary.business.category.CategoryInterface import CategoryInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.directory.Directory import Directory
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


