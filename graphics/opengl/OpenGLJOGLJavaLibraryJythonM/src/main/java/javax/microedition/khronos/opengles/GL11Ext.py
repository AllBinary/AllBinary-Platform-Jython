# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package javax.microedition.khronos.opengles

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.javax.microedition.khronos.opengles.GL import GL


# Java interface
@java_inherited_overloads
class GL11Ext(GL):
    GL_MATRIX_INDEX_ARRAY_BUFFER_BINDING_OES = 35742
    GL_MATRIX_INDEX_ARRAY_OES = 34884
    GL_MATRIX_INDEX_ARRAY_POINTER_OES = 34889
    GL_MATRIX_INDEX_ARRAY_SIZE_OES = 34886
    GL_MATRIX_INDEX_ARRAY_STRIDE_OES = 34888
    GL_MATRIX_INDEX_ARRAY_TYPE_OES = 34887
    GL_MATRIX_PALETTE_OES = 34880
    GL_MAX_PALETTE_MATRICES_OES = 34882
    GL_MAX_VERTEX_UNITS_OES = 34468
    GL_TEXTURE_CROP_RECT_OES = 35741
    GL_WEIGHT_ARRAY_BUFFER_BINDING_OES = 34974
    GL_WEIGHT_ARRAY_OES = 34477
    GL_WEIGHT_ARRAY_POINTER_OES = 34476
    GL_WEIGHT_ARRAY_SIZE_OES = 34475
    GL_WEIGHT_ARRAY_STRIDE_OES = 34474
    GL_WEIGHT_ARRAY_TYPE_OES = 34473
    

    @java_hints(target="int", pname="int", param="list[float]", offset="int")
    def glTexParameterfv(self, target, pname, param, offset):
        raise NotImplementedError()
    

    @java_hints(matrixpaletteindex="int")
    def glCurrentPaletteMatrixOES(self, matrixpaletteindex):
        raise NotImplementedError()
    

    @java_hints(x="float", y="float", z="float", width="float", height="float")
    def glDrawTexfOES(self, x, y, z, width, height):
        raise NotImplementedError()
    

    @java_hints(coords="list[float]", offset="int")
    def glDrawTexfvOES_j2(self, coords, offset):
        raise NotImplementedError()
    

    @java_hints(coords="FloatBuffer")
    def glDrawTexfvOES_j1(self, coords):
        raise NotImplementedError()

    def glDrawTexfvOES(self, *args):
        implementation = GL11Ext.__dict__.get("glDrawTexfvOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glDrawTexfvOES(*args)
    

    @java_hints(x="int", y="int", z="int", width="int", height="int")
    def glDrawTexiOES(self, x, y, z, width, height):
        raise NotImplementedError()
    

    @java_hints(coords="list[int]", offset="int")
    def glDrawTexivOES_j2(self, coords, offset):
        raise NotImplementedError()
    

    @java_hints(coords="IntBuffer")
    def glDrawTexivOES_j1(self, coords):
        raise NotImplementedError()

    def glDrawTexivOES(self, *args):
        implementation = GL11Ext.__dict__.get("glDrawTexivOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glDrawTexivOES(*args)
    

    @java_hints(x="int", y="int", z="int", width="int", height="int")
    def glDrawTexsOES(self, x, y, z, width, height):
        raise NotImplementedError()
    

    @java_hints(coords="list[int]", offset="int")
    def glDrawTexsvOES_j2(self, coords, offset):
        raise NotImplementedError()
    

    @java_hints(coords="ShortBuffer")
    def glDrawTexsvOES_j1(self, coords):
        raise NotImplementedError()

    def glDrawTexsvOES(self, *args):
        implementation = GL11Ext.__dict__.get("glDrawTexsvOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glDrawTexsvOES(*args)
    

    @java_hints(x="int", y="int", z="int", width="int", height="int")
    def glDrawTexxOES(self, x, y, z, width, height):
        raise NotImplementedError()
    

    @java_hints(coords="list[int]", offset="int")
    def glDrawTexxvOES_j2(self, coords, offset):
        raise NotImplementedError()
    

    @java_hints(coords="IntBuffer")
    def glDrawTexxvOES_j1(self, coords):
        raise NotImplementedError()

    def glDrawTexxvOES(self, *args):
        implementation = GL11Ext.__dict__.get("glDrawTexxvOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glDrawTexxvOES(*args)
    

    @java_hints(cap="int")
    def glEnable(self, cap):
        raise NotImplementedError()
    

    @java_hints(array="int")
    def glEnableClientState(self, array):
        raise NotImplementedError()
    

    def glLoadPaletteFromModelViewMatrixOES(self):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glMatrixIndexPointerOES_j4_1(self, size, type_, stride, pointer):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(size="int", type_="int", stride="int", offset="int")
    def glMatrixIndexPointerOES_j4_2(self, size, type_, stride, offset):
        raise NotImplementedError()

    def glMatrixIndexPointerOES(self, *args):
        if len(args) == 4 and True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool) and isinstance(args[2], (int, long)) and not isinstance(args[2], bool) and (args[3] is None or any(base.__name__ == "Buffer" for base in type(args[3]).__mro__)):
            return GL11Ext.__dict__["glMatrixIndexPointerOES_j4_1"].__get__(self, GL11Ext)(*args)
        if len(args) == 4:
            return GL11Ext.__dict__["glMatrixIndexPointerOES_j4_2"].__get__(self, GL11Ext)(*args)
        implementation = GL11Ext.__dict__.get("glMatrixIndexPointerOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glMatrixIndexPointerOES(*args)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(size="int", type_="int", stride="int", pointer="Buffer")
    def glWeightPointerOES_j4_1(self, size, type_, stride, pointer):
        raise NotImplementedError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(size="int", type_="int", stride="int", offset="int")
    def glWeightPointerOES_j4_2(self, size, type_, stride, offset):
        raise NotImplementedError()

    def glWeightPointerOES(self, *args):
        if len(args) == 4 and True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool) and isinstance(args[2], (int, long)) and not isinstance(args[2], bool) and (args[3] is None or any(base.__name__ == "Buffer" for base in type(args[3]).__mro__)):
            return GL11Ext.__dict__["glWeightPointerOES_j4_1"].__get__(self, GL11Ext)(*args)
        if len(args) == 4:
            return GL11Ext.__dict__["glWeightPointerOES_j4_2"].__get__(self, GL11Ext)(*args)
        implementation = GL11Ext.__dict__.get("glWeightPointerOES_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, GL11Ext)(*args)
        return super(GL11Ext, self).glWeightPointerOES(*args)
# from java.nio.Buffer import Buffer
# from java.nio.FloatBuffer import FloatBuffer
# from java.nio.IntBuffer import IntBuffer
# from java.nio.ShortBuffer import ShortBuffer


